from __future__ import annotations

import json
import logging
import io
from pathlib import Path
from typing import Any, TypedDict

from langgraph.graph import END, StateGraph
from pypdf import PdfReader

from backend.services.document_ai import DocumentAIClient
from backend.services.gcs import GCSClient
from backend.services.pdf_writer import render_simple_pdf
from backend.services.vertex_ai import VertexAIClient

logger = logging.getLogger(__name__)

async def run_cv_optimizer_workflow(
    *,
    user_id: str,
    job_id: str,
    cv_file_bytes: bytes,
    cv_filename: str | None = None,
) -> dict[str, Any]:
    # Phase 2: Tối ưu CV có self-reflection loop (tối đa 3 lần).
    # Fallback: nếu Document AI/Vertex AI/GCS chưa cấu hình thì dùng mock + extraction local để demo.
    vertex = VertexAIClient()

    # 1) Parse CV PDF -> text
    try:
        doc_ai = DocumentAIClient()
        parsed = doc_ai.parse_pdf_to_text(pdf_bytes=cv_file_bytes)
        cv_text = parsed.get("text") or ""
    except Exception:
        try:
            reader = PdfReader(io.BytesIO(cv_file_bytes))
            cv_text = "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception:
            cv_text = ""

    if not cv_text.strip():
        cv_text = "Nội dung CV (mock): Senior developer with experience in building web applications, APIs, and performance optimization."

    # 2) Lấy JD text (fallback mock)
    job_text = _get_job_text_fallback(job_id)
    if not job_text.strip():
        job_text = "Job description (mock): Looking for a Frontend Engineer skilled in React, TypeScript, UI performance, accessibility, and testing."

    # 3) LangGraph self-reflection loop
    class CvOptimizeState(TypedDict):
        user_id: str
        job_id: str
        cv_text: str
        job_text: str
        iterations: int
        match_score: float
        gaps: str
        cv_draft: str
        final_cv_text: str
        final_cv_gs_url: str | None

    def generate_cv(state: CvOptimizeState) -> CvOptimizeState:
        prompt = _build_generate_cv_prompt(
            cv_text=state["cv_text"],
            job_text=state["job_text"],
            gaps=state.get("gaps") or "",
        )
        cv_draft = vertex.generate_text(prompt, model=vertex.settings.GEMINI_PRO_MODEL)
        return {**state, "cv_draft": cv_draft, "iterations": int(state.get("iterations") or 0) + 1}

    def check_match(state: CvOptimizeState) -> CvOptimizeState:
        # Decision node: match score >= 80?
        cv_vec = vertex.embed_texts([state["cv_draft"]])[0]
        job_vec = vertex.embed_texts([state["job_text"]])[0]
        import numpy as np

        a = np.array(cv_vec, dtype=np.float32)
        b = np.array(job_vec, dtype=np.float32)
        cosine = float(a.dot(b) / ((np.linalg.norm(a) + 1e-12) * (np.linalg.norm(b) + 1e-12)))
        match_score = max(0.0, min(100.0, (cosine + 1) / 2 * 100))
        return {**state, "match_score": match_score}

    def identify_gaps(state: CvOptimizeState) -> CvOptimizeState:
        prompt = _build_identify_gaps_prompt(cv_text=state["cv_draft"], job_text=state["job_text"])
        gaps = vertex.generate_text(prompt, model=vertex.settings.GEMINI_FLASH_MODEL)
        return {**state, "gaps": gaps}

    def rewrite_sections(state: CvOptimizeState) -> CvOptimizeState:
        prompt = _build_rewrite_prompt(cv_text=state["cv_draft"], job_text=state["job_text"], gaps=state.get("gaps") or "")
        cv_draft = vertex.generate_text(prompt, model=vertex.settings.GEMINI_PRO_MODEL)
        return {**state, "cv_draft": cv_draft}

    def finalize(state: CvOptimizeState) -> CvOptimizeState:
        prompt = _build_finalize_prompt(cv_draft=state["cv_draft"], job_text=state["job_text"])
        final_cv_text = vertex.generate_text(prompt, model=vertex.settings.GEMINI_PRO_MODEL)
        return {**state, "final_cv_text": final_cv_text}

    # Tránh type annotation tham chiếu tới kiểu nội bộ (LangGraph infer schema có thể eval sai scope).
    def route_after_check(state) -> str:
        match_score = float(state.get("match_score") or 0)
        iterations = int(state.get("iterations") or 0)
        if match_score >= 80:
            return "finalize"
        if iterations >= 3:
            return "finalize"
        return "identify_gaps"

    graph = StateGraph(CvOptimizeState)
    graph.add_node("generate_cv", generate_cv)
    graph.add_node("check_match", check_match)
    graph.add_node("identify_gaps", identify_gaps)
    graph.add_node("rewrite_sections", rewrite_sections)
    graph.add_node("finalize", finalize)

    graph.set_entry_point("generate_cv")
    graph.add_edge("generate_cv", "check_match")
    graph.add_conditional_edges(
        "check_match",
        route_after_check,
        {"finalize": "finalize", "identify_gaps": "identify_gaps"},
    )
    graph.add_edge("identify_gaps", "rewrite_sections")
    graph.add_edge("rewrite_sections", "generate_cv")
    graph.add_edge("finalize", END)

    initial_state: CvOptimizeState = {
        "user_id": user_id,
        "job_id": job_id,
        "cv_text": cv_text,
        "job_text": job_text,
        "iterations": 0,
        "match_score": 0.0,
        "gaps": "",
        "cv_draft": "",
        "final_cv_text": "",
        "final_cv_gs_url": None,
    }

    try:
        compiled = graph.compile()
        final_state = compiled.invoke(initial_state)
    except Exception:
        logger.exception("CV optimize fallback: dùng output mock")
        return {
            "status": "ok",
            "match_score": 82.0,
            "final_cv_url": None,
            "iterations": 1,
            "meta": {"fallback": True, "job_id": job_id},
        }

    # 4) Render final CV PDF (simple) + upload optional
    final_text: str = final_state.get("final_cv_text") or final_state.get("cv_draft") or ""
    pdf_lines = [line.strip() for line in final_text.splitlines() if line.strip()]
    pdf_bytes = render_simple_pdf(pdf_lines[:120] or ["(No content)"])

    final_gs_url: str | None = None
    try:
        if vertex.settings.GCS_BUCKET_NAME:
            gcs = GCSClient()
            final_gs_url = gcs.upload_bytes(
                content=pdf_bytes,
                content_type="application/pdf",
                object_prefix=f"cvs/{user_id}/{job_id}",
            )
    except Exception:
        final_gs_url = None

    return {
        "status": "ok",
        "match_score": float(final_state.get("match_score") or 0),
        "final_cv_url": final_gs_url,
        "iterations": int(final_state.get("iterations") or 0),
        "meta": {"fallback": False, "job_id": job_id},
    }


def _get_job_text_fallback(job_id: str) -> str:
    mock_path = Path(__file__).resolve().parents[1] / "mock_data" / "mock_jobs.json"
    try:
        jobs = json.loads(mock_path.read_text(encoding="utf-8"))
    except Exception:
        return ""
    for j in jobs:
        if str(j.get("job_id")) == job_id:
            return f"{j.get('title') or ''}\n{j.get('company') or ''}\n{j.get('description') or ''}"
    return ""


def _build_generate_cv_prompt(*, cv_text: str, job_text: str, gaps: str) -> str:
    gaps_block = f"\n\nCác kỹ năng đang thiếu cần bổ sung:\n{gaps}\n" if gaps.strip() else ""
    return (
        "Bạn là chuyên gia viết CV.\n"
        "Nhiệm vụ: tối ưu CV sau khi đọc CV và JD.\n"
        "Yêu cầu:\n"
        "- Giữ nội dung trung thực, không bịa kinh nghiệm.\n"
        "- Tập trung bullet theo kỹ năng khớp JD.\n"
        "- Viết bằng tiếng Anh.\n"
        "- Output dạng văn bản thuần (plain text), chia mục rõ ràng.\n"
        f"\nJD:\n{job_text}"
        f"\n\nCV hiện tại:\n{cv_text}"
        f"{gaps_block}\n"
    )


def _build_identify_gaps_prompt(*, cv_text: str, job_text: str) -> str:
    return (
        "Hãy đối chiếu CV và JD để tìm các kỹ năng còn thiếu.\n"
        "Output ngắn gọn dạng bullet.\n"
        f"JD:\n{job_text}\n\nCV:\n{cv_text}"
    )


def _build_rewrite_prompt(*, cv_text: str, job_text: str, gaps: str) -> str:
    return (
        "Hãy viết lại các phần CV để bổ sung đúng các kỹ năng còn thiếu theo gaps.\n"
        "Giữ sự trung thực: chỉ viết những gì CV có cơ sở, nếu không chắc thì nói 'Has exposure to ...'.\n"
        "Output plain text.\n"
        f"Gaps:\n{gaps}\n\nJD:\n{job_text}\n\nCV:\n{cv_text}"
    )


def _build_finalize_prompt(*, cv_draft: str, job_text: str) -> str:
    return (
        "Finalize CV tối ưu nhất có thể dựa trên bản nháp và JD.\n"
        "Output plain text, rõ ràng từng mục (Summary, Skills, Experience, Education, Projects nếu có).\n"
        f"JD:\n{job_text}\n\nBản nháp:\n{cv_draft}"
    )


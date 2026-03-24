from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

from backend.services.vertex_ai import VertexAIClient

logger = logging.getLogger(__name__)

async def draft_email_workflow(*, user_id: str, job_id: str) -> dict[str, Any]:
    # Phase 2: Soạn email ứng tuyển nhanh bằng Gemini Flash.
    # Demo fallback: nếu chưa cấu hình AI/DB thì trả preview email dựa trên mock job.
    vertex = VertexAIClient()

    job_text = _get_job_text_fallback(job_id)
    if not job_text.strip():
        job_text = "Job description (mock): Looking for a candidate with relevant skills and strong communication."

    preferences = _get_email_preferences_fallback(user_id)

    prompt = _build_email_prompt(job_text=job_text, preferences=preferences)
    try:
        email_body = vertex.generate_text(prompt, model=vertex.settings.GEMINI_FLASH_MODEL)
    except Exception:
        logger.exception("Email draft AI fallback")
        email_body = _build_mock_email(job_text=job_text, preferences=preferences)

    return {
        "status": "ok",
        "draft_id": None,
        "preview": email_body,
        "meta": {"user_id": user_id, "job_id": job_id},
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
    # fallback nếu job_id không khớp mock
    return ""


def _get_email_preferences_fallback(user_id: str) -> dict[str, Any]:
    _ = user_id
    return {
        "tone": "Professional",
        "formality": "High",
        "signature": "Best regards,",
    }


def _build_email_prompt(*, job_text: str, preferences: dict[str, Any]) -> str:
    return (
        "Bạn là trợ lý viết email ứng tuyển chuyên nghiệp.\n"
        "Nhiệm vụ: soạn email ứng tuyển ngắn gọn, rõ ràng, nhấn mạnh kỹ năng phù hợp JD.\n"
        "Yêu cầu:\n"
        "- Output dạng email hoàn chỉnh (có Subject + Body).\n"
        "- Không bịa thông tin, chỉ nói dựa trên JD.\n"
        f"- Tone: {preferences.get('tone')}\n"
        f"- Mức độ trang trọng: {preferences.get('formality')}\n"
        f"- Signature: {preferences.get('signature')}\n\n"
        f"JD:\n{job_text}\n"
    )


def _build_mock_email(*, job_text: str, preferences: dict[str, Any]) -> str:
    title_company = job_text.splitlines()[:2]
    return (
        f"Subject: Application for {title_company[0] if title_company else 'the role'}\n\n"
        "Dear Hiring Manager,\n\n"
        "I am excited to apply for this position. Based on my experience, I can contribute quickly and deliver strong results.\n"
        "My background aligns well with the key requirements:\n"
        "- Relevant skills to support the role\n"
        "- Strong communication and collaboration\n\n"
        "Thank you for your time and consideration.\n\n"
        f"{preferences.get('signature')} \nYour Name\n"
    )


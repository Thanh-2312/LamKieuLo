from __future__ import annotations

import logging
from typing import Any, TypedDict

logger = logging.getLogger(__name__)

try:
    from langgraph.graph import END, StateGraph
except Exception:  # pragma: no cover
    END = None
    StateGraph = None  # type: ignore[assignment]


class JobHuntState(TypedDict, total=False):
    user_id: str
    query: str
    jobs: list[dict[str, Any]]
    matches: list[dict[str, Any]]


def _ensure_langgraph() -> None:
    if StateGraph is None or END is None:
        raise RuntimeError("LangGraph chưa được cài đặt hoặc không sẵn sàng")


def build_job_hunt_graph():
    _ensure_langgraph()

    def fetch_jobs(state: JobHuntState) -> JobHuntState:
        raise NotImplementedError("Node fetch_jobs chưa triển khai ở Phase 1")

    def embed_and_search(state: JobHuntState) -> JobHuntState:
        raise NotImplementedError("Node embed_and_search chưa triển khai ở Phase 1")

    def filter_and_finalize(state: JobHuntState) -> JobHuntState:
        raise NotImplementedError("Node filter_and_finalize chưa triển khai ở Phase 1")

    graph = StateGraph(JobHuntState)
    graph.add_node("fetch_jobs", fetch_jobs)
    graph.add_node("embed_and_search", embed_and_search)
    graph.add_node("filter_and_finalize", filter_and_finalize)
    graph.set_entry_point("fetch_jobs")
    graph.add_edge("fetch_jobs", "embed_and_search")
    graph.add_edge("embed_and_search", "filter_and_finalize")
    graph.add_edge("filter_and_finalize", END)
    return graph.compile()


class CvOptimizeState(TypedDict, total=False):
    user_id: str
    job_id: str
    cv_text: str
    match_score: float
    final_cv_url: str
    iterations: int


def build_cv_optimize_graph():
    _ensure_langgraph()

    def generate_cv(state: CvOptimizeState) -> CvOptimizeState:
        raise NotImplementedError("Node generate_cv chưa triển khai ở Phase 1")

    def check_match(state: CvOptimizeState) -> CvOptimizeState:
        raise NotImplementedError("Node check_match chưa triển khai ở Phase 1")

    def identify_gaps(state: CvOptimizeState) -> CvOptimizeState:
        raise NotImplementedError("Node identify_gaps chưa triển khai ở Phase 1")

    def rewrite_sections(state: CvOptimizeState) -> CvOptimizeState:
        raise NotImplementedError("Node rewrite_sections chưa triển khai ở Phase 1")

    def finalize(state: CvOptimizeState) -> CvOptimizeState:
        raise NotImplementedError("Node finalize chưa triển khai ở Phase 1")

    graph = StateGraph(CvOptimizeState)
    graph.add_node("generate_cv", generate_cv)
    graph.add_node("check_match", check_match)
    graph.add_node("identify_gaps", identify_gaps)
    graph.add_node("rewrite_sections", rewrite_sections)
    graph.add_node("finalize", finalize)

    graph.set_entry_point("generate_cv")
    graph.add_edge("generate_cv", "check_match")
    graph.add_edge("check_match", "identify_gaps")
    graph.add_edge("identify_gaps", "rewrite_sections")
    graph.add_edge("rewrite_sections", "check_match")
    graph.add_edge("finalize", END)

    return graph.compile()


class InterviewCoachState(TypedDict, total=False):
    user_id: str
    job_id: str
    turns: list[dict[str, Any]]
    feedback: str


def build_interview_coach_graph():
    _ensure_langgraph()

    def generate_question(state: InterviewCoachState) -> InterviewCoachState:
        raise NotImplementedError("Node generate_question chưa triển khai ở Phase 1")

    def evaluate_answer(state: InterviewCoachState) -> InterviewCoachState:
        raise NotImplementedError("Node evaluate_answer chưa triển khai ở Phase 1")

    graph = StateGraph(InterviewCoachState)
    graph.add_node("generate_question", generate_question)
    graph.add_node("evaluate_answer", evaluate_answer)
    graph.set_entry_point("generate_question")
    graph.add_edge("generate_question", "evaluate_answer")
    graph.add_edge("evaluate_answer", END)
    return graph.compile()


class EmailDraftState(TypedDict, total=False):
    user_id: str
    job_id: str
    tone: str
    email_draft: str


def build_email_drafter_graph():
    _ensure_langgraph()

    def draft_email(state: EmailDraftState) -> EmailDraftState:
        raise NotImplementedError("Node draft_email chưa triển khai ở Phase 1")

    graph = StateGraph(EmailDraftState)
    graph.add_node("draft_email", draft_email)
    graph.set_entry_point("draft_email")
    graph.add_edge("draft_email", END)
    return graph.compile()


class CalendarManageState(TypedDict, total=False):
    user_id: str
    invite_payload: dict[str, Any]
    decision: str
    reply_draft: str
    event_id: str


def build_calendar_manager_graph():
    _ensure_langgraph()

    def parse_invite(state: CalendarManageState) -> CalendarManageState:
        raise NotImplementedError("Node parse_invite chưa triển khai ở Phase 1")

    def check_availability(state: CalendarManageState) -> CalendarManageState:
        raise NotImplementedError("Node check_availability chưa triển khai ở Phase 1")

    def propose_or_accept(state: CalendarManageState) -> CalendarManageState:
        raise NotImplementedError("Node propose_or_accept chưa triển khai ở Phase 1")

    graph = StateGraph(CalendarManageState)
    graph.add_node("parse_invite", parse_invite)
    graph.add_node("check_availability", check_availability)
    graph.add_node("propose_or_accept", propose_or_accept)

    graph.set_entry_point("parse_invite")
    graph.add_edge("parse_invite", "check_availability")
    graph.add_edge("check_availability", "propose_or_accept")
    graph.add_edge("propose_or_accept", END)
    return graph.compile()


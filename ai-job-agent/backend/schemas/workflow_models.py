from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field


class JobHuntTriggerRequest(BaseModel):
    user_id: str
    query: str | None = None
    limit: int = Field(default=50, ge=1, le=200)


class JobMatchItem(BaseModel):
    job_id: str
    title: str | None = None
    company: str | None = None
    match_score: float = Field(ge=0, le=100)
    source: str | None = None


class JobHuntTriggerResponse(BaseModel):
    status: str
    matches: list[JobMatchItem] = []
    meta: dict[str, Any] = {}


class CvOptimizeRequest(BaseModel):
    user_id: str
    job_id: str


class CvOptimizeResponse(BaseModel):
    status: str
    match_score: float | None = None
    final_cv_url: str | None = None
    iterations: int = 0
    meta: dict[str, Any] = {}


class InterviewStartRequest(BaseModel):
    user_id: str
    job_id: str


class InterviewSummary(BaseModel):
    session_id: str
    status: str
    feedback: str | None = None
    scores: list[float] = []
    meta: dict[str, Any] = {}


class EmailDraftRequest(BaseModel):
    user_id: str
    job_id: str


class EmailDraftResponse(BaseModel):
    status: str
    draft_id: str | None = None
    preview: str | None = None
    meta: dict[str, Any] = {}


class CalendarInviteWebhookRequest(BaseModel):
    user_id: str
    invite_payload: dict[str, Any]


class CalendarInviteWebhookResponse(BaseModel):
    status: str
    event_id: str | None = None
    reply_draft: str | None = None
    meta: dict[str, Any] = {}


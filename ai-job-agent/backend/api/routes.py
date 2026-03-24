from __future__ import annotations

import logging
from typing import Any

from fastapi import APIRouter, File, Form, UploadFile, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse

from backend.agents.calendar_manager import manage_calendar_invite_workflow
from backend.agents.cv_optimizer import run_cv_optimizer_workflow
from backend.agents.email_drafter import draft_email_workflow
from backend.agents.interview_coach import run_interview_session
from backend.agents.job_hunter import run_job_hunter_workflow
from backend.schemas.workflow_models import (
    CalendarInviteWebhookRequest,
    CalendarInviteWebhookResponse,
    CvOptimizeResponse,
    EmailDraftResponse,
    EmailDraftRequest,
    InterviewStartRequest,
    JobHuntTriggerRequest,
    JobHuntTriggerResponse,
)

router = APIRouter(prefix="/api/workflows", tags=["workflows"])

logger = logging.getLogger(__name__)


def _not_implemented_response(detail: str, status_code: int = 501) -> JSONResponse:
    return JSONResponse(status_code=status_code, content={"status": "not_implemented", "detail": detail})


@router.post("/job-hunt/trigger", response_model=JobHuntTriggerResponse)
async def job_hunt_trigger(payload: JobHuntTriggerRequest) -> JobHuntTriggerResponse | JSONResponse:
    try:
        result: dict[str, Any] = await run_job_hunter_workflow(
            user_id=payload.user_id,
            query=payload.query,
            limit=payload.limit,
        )
        return JobHuntTriggerResponse(**result)
    except NotImplementedError as e:
        return _not_implemented_response(str(e))


@router.post("/cv-optimize", response_model=CvOptimizeResponse)
async def cv_optimize(
    user_id: str = Form(...),
    job_id: str = Form(...),
    cv_file: UploadFile = File(...),
) -> CvOptimizeResponse | JSONResponse:
    try:
        cv_bytes = await cv_file.read()
        result: dict[str, Any] = await run_cv_optimizer_workflow(
            user_id=user_id,
            job_id=job_id,
            cv_file_bytes=cv_bytes,
            cv_filename=cv_file.filename,
        )
        return CvOptimizeResponse(**result)
    except NotImplementedError as e:
        return _not_implemented_response(str(e))


@router.websocket("/interview/ws")
async def interview_ws(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        payload = await websocket.receive_json()
        req = InterviewStartRequest.model_validate(payload)
        await run_interview_session(user_id=req.user_id, job_id=req.job_id, websocket=websocket)
    except WebSocketDisconnect:
        return
    except NotImplementedError as e:
        await websocket.send_json({"status": "not_implemented", "detail": str(e)})
    except Exception:
        logger.exception("Interview WS error")
        await websocket.send_json({"status": "error", "detail": "Internal error"})


@router.post("/email/draft", response_model=EmailDraftResponse)
async def email_draft(payload: EmailDraftRequest) -> EmailDraftResponse | JSONResponse:
    try:
        result: dict[str, Any] = await draft_email_workflow(user_id=payload.user_id, job_id=payload.job_id)
        return EmailDraftResponse(**result)
    except NotImplementedError as e:
        return _not_implemented_response(str(e))


@router.post("/calendar/invite", response_model=CalendarInviteWebhookResponse)
async def calendar_invite(payload: CalendarInviteWebhookRequest) -> CalendarInviteWebhookResponse | JSONResponse:
    try:
        result: dict[str, Any] = await manage_calendar_invite_workflow(
            user_id=payload.user_id,
            invite_payload=payload.invite_payload,
        )
        return CalendarInviteWebhookResponse(**result)
    except NotImplementedError as e:
        return _not_implemented_response(str(e))


import logging

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import get_ai_service
from app.api.schemas import ChatRequest, ChatResponse
from app.services.ai_service import AIService

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post(
    "/chat",
    response_model=ChatResponse,
)
def chat(
    request: ChatRequest,
    service: AIService = Depends(get_ai_service),
):

    try:
        response = service.chat(request.question)

    except ValueError as exc:
        # Raised by tools for bad/unsafe input (e.g. a malformed
        # calculator expression or a non-SELECT SQL query).
        logger.warning("Rejected chat request: %s", exc)
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    except Exception as exc:
        logger.exception("Unhandled error while answering chat request")
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the answer.",
        ) from exc

    return response

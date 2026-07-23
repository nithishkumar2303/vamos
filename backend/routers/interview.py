from fastapi import APIRouter
from pydantic import BaseModel
from services.interview_service import InterviewService

router = APIRouter(
    prefix="/interview",
    tags=["Interview"]
)

service = InterviewService()

class CandidateRequest(BaseModel):
    candidate: dict
class AnswerRequest(BaseModel):
    session_id: str
    answer: str
@router.post("/start")
def start_interview(request: CandidateRequest):
    result = service.start_interview(request.candidate)

    return {
        "success": True,
        **result
    }
@router.post("/answer")
def submit_answer(request: AnswerRequest):

    result = service.submit_answer(
        request.session_id,
        request.answer
    )

    return {
        "success": True,
        **result
    }
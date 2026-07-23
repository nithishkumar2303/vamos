from fastapi import APIRouter, HTTPException
from services.ai_service import AIService

router = APIRouter(
    prefix="/test",
    tags=["Test"]
)

ai = AIService()


@router.get("/ai")
def test_ai():

    try:
        response = ai.generate(
            "Say hello in one sentence."
        )

        return {
            "success": True,
            "response": response
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
from fastapi import APIRouter, HTTPException
from .models import EmailRequest, EmailResponse
from .services import generate_email_content
from .logger import setup_logger

router = APIRouter()
logger = setup_logger()


@router.post("/generate-email", response_model=EmailResponse)
def generate_email(request: EmailRequest):
    logger.info(f"Received email generation request for recipient: {request.recipient}")

    try:
        result = generate_email_content(request)
    except Exception as e:
        logger.error(f"Email generation failed: {e}")
        raise HTTPException(status_code=503, detail=str(e))

    return {"email": result}
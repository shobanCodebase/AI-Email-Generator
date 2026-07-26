from pydantic import BaseModel, Field


class EmailRequest(BaseModel):
    purpose: str = Field(..., min_length=5, max_length=500, description="The purpose of the email")
    tone: str = Field(..., min_length=3, max_length=50, description="The tone of the email, e.g. Professional, Casual")
    recipient: str = Field(..., min_length=2, max_length=100, description="Who the email is addressed to")


class EmailResponse(BaseModel):
    email: str
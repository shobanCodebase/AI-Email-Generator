from .models import EmailRequest


def build_prompt(request: EmailRequest) -> tuple[str, str]:
    system_prompt = (
        "You are a professional email-writing assistant. "
        "Write clear, well-structured, complete emails based on "
        "the purpose, tone, and recipient provided by the user."
    )

    user_prompt = (
        f"Purpose: {request.purpose}\n"
        f"Tone: {request.tone}\n"
        f"Recipient: {request.recipient}\n\n"
        f"Write a complete professional email including a subject line, "
        f"greeting, body, and sign-off."
    )

    return system_prompt, user_prompt
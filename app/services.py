from groq import Groq, APIConnectionError, RateLimitError, APIStatusError
from .config import GROQ_API_KEY, MODEL_NAME
from .models import EmailRequest
from .prompts import build_prompt
from .logger import setup_logger

client = Groq(api_key=GROQ_API_KEY)
logger = setup_logger()


def generate_email_content(request: EmailRequest) -> str:
    system_prompt, user_prompt = build_prompt(request)

    try:
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
    except RateLimitError as e:
        logger.error(f"Rate limit error: {e}")
        raise Exception("Rate limit exceeded. Please try again shortly.") from e
    except APIConnectionError as e:
        logger.error(f"API connection error: {e}")
        raise Exception("Could not connect to the AI service. Check your internet connection.") from e
    except APIStatusError as e:
        logger.error(f"API status error: {e}")
        raise Exception("An error occurred while generating the email.") from e

    return response.choices[0].message.content
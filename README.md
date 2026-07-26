# AI Email Generator

A FastAPI-based backend service that generates professional email drafts using an LLM (via Groq), based on a purpose, tone, and recipient provided by the user.

## Features

- Validates user input using Pydantic (type + content constraints)
- Generates email content via an LLM (Groq's `openai/gpt-oss-20b`)
- Handles API failures gracefully (rate limits, connection errors, invalid auth)
- Logs both successful requests and specific failure types
- Auto-generated interactive API docs via Swagger UI and ReDoc
- Routes organized using FastAPI's `APIRouter` for maintainability

## Tech Stack

- FastAPI
- Pydantic
- Groq API (LLM provider)
- Uvicorn (ASGI server)
- python-dotenv

## Setup

1. Clone the repository and navigate into it:
```bash
git clone <your-repo-url>
cd ai-email-generator
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\Activate.ps1   # Windows PowerShell
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project root:
```bash
    GROQ_API_KEY=your_groq_api_key_here
    MODEL_NAME=openai/gpt-oss-20b
```
5. Run the server:
```bash
uvicorn app.main:app --reload
```

6. Open `http://127.0.0.1:8000/docs` to test the API interactively.

## API Usage

**POST** `/generate-email`

Request:
```json
{
  "purpose": "Request internship opportunity",
  "tone": "Professional",
  "recipient": "HR Manager"
}
```

Response:
```json
{
  "email": "Subject: Internship Opportunity Inquiry\n\nDear HR Manager, ..."
}
```

**GET** `/health` — returns `{"status": "ok"}`, used for uptime/monitoring checks.

## Project Structure
```bash
ai-email-generator/
├── app/
│   ├── main.py       # FastAPI app instance, base routes (/, /health), router registration
│   ├── api.py        # /generate-email route (APIRouter)
│   ├── services.py   # LLM integration logic (Groq calls, error handling)
│   ├── prompts.py    # Prompt templates (system + user prompt construction)
│   ├── models.py     # Pydantic request/response schemas + validation rules
│   ├── config.py     # Environment variable loading (API key, model name)
│   └── logger.py     # Logging setup (named logger, file handler)
├── .env
├── requirements.txt
├── README.md
└── .gitignore
```

## Known Limitations

- Generated emails may include placeholder text (e.g., `[Your Name]`) when insufficient sender/company details are provided in the request.
- No authentication on the API endpoint currently — intended for local/development use.
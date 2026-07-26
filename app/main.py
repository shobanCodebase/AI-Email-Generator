from fastapi import FastAPI
from .logger import setup_logger
from .api import router

app = FastAPI()
logger = setup_logger()
app.include_router(router)


@app.get("/")
def read_root():
    return {"message": "AI Email Generator API is running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
import logging

from fastapi import FastAPI

from app.api import questions, answers
from app.database import engine
from app.models import question, answer

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

question.Base.metadata.create_all(bind=engine)
answer.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Q&A API Service",
    description="API сервис для вопросов и ответов",
    version="1.0.0"
)

app.include_router(questions.router, prefix="/questions", tags=["questions"])
app.include_router(answers.router, prefix="/answers", tags=["answers"])

@app.get("/")
def read_root():
    return {"message": "Q&A API Service"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}

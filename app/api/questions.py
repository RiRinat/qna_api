from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import crud
from app.database import get_db
from app.schemas.question import Question, QuestionCreate, QuestionWithAnswers

router = APIRouter()


@router.get("/", response_model=List[Question])
def read_questions(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    questions = crud.question.get_questions(db, skip=skip, limit=limit)
    return questions


@router.post("/", response_model=Question, status_code=status.HTTP_201_CREATED)
def create_question(question: QuestionCreate, db: Session = Depends(get_db)):
    if not question.text.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Question text cannot be empty"
        )
    return crud.question.create_question(db=db, question=question)


@router.get("/{question_id}", response_model=QuestionWithAnswers)
def read_question(question_id: int, db: Session = Depends(get_db)):
    db_question = crud.question.get_question(db, question_id=question_id)
    if db_question is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    return db_question


@router.delete("/{question_id}")
def delete_question(question_id: int, db: Session = Depends(get_db)):
    success = crud.question.delete_question(db, question_id=question_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Question not found"
        )
    return {"message": "Question deleted successfully"}


from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from pydantic import BaseModel, Field, field_validator
from datetime import datetime
import logging

from app.database import engine, SessionLocal, Base
from app.models import Question
from app.troubleshooting import troubleshoot_circuit


# ---------- Logging Configuration ----------

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger("CircuitSage")


# ---------- Database Initialization ----------

Base.metadata.create_all(bind=engine)


# ---------- FastAPI Application ----------

app = FastAPI(
    title="CircuitSage",
    description="AI-powered Electronics Circuit Assistant",
    version="1.0.0"
)

STATIC_DIR = Path(__file__).parent / "static"

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)

logger.info("CircuitSage application initialized successfully")


# ---------- Database Dependency ----------

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# ---------- Request Models ----------

class QuestionRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=300,
        description="Enter your electronics question"
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value):
        if not value.strip():
            raise ValueError("Question cannot be empty")

        return value.strip()


class TroubleshootRequest(BaseModel):
    problem: str = Field(
        min_length=3,
        max_length=100,
        description="Enter an electronics problem"
    )


# ---------- Response Models ----------

class HomeResponse(BaseModel):
    message: str
    status: str


class HealthResponse(BaseModel):
    project: str
    status: str
    message: str


class AskResponse(BaseModel):
    id: int
    received_question: str
    message: str


class QuestionResponse(BaseModel):
    id: int
    question: str
    created_at: datetime


class DeleteQuestionResponse(BaseModel):
    message: str
    deleted_id: int


class UpdateQuestionResponse(BaseModel):
    message: str
    id: int
    updated_question: str


class TroubleshootResponse(BaseModel):
    problem: str
    analysis: dict


# ---------- Home Endpoint ----------

@app.get("/", response_model=HomeResponse)
def home():
    return {
        "message": "Welcome to CircuitSage!",
        "status": "Application is running successfully"
    }


# ---------- Dashboard Endpoint ----------

@app.get("/dashboard", include_in_schema=False)
def dashboard():
    return FileResponse(STATIC_DIR / "index.html")


# ---------- Health Check Endpoint ----------

@app.get("/health", response_model=HealthResponse)
def health_check():
    return {
        "project": "CircuitSage",
        "status": "Healthy",
        "message": "Backend is working properly"
    }


# ---------- Ask Question Endpoint ----------

@app.post("/ask", response_model=AskResponse)
def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db)
):
    try:
        new_question = Question(question=request.question)

        db.add(new_question)
        db.commit()
        db.refresh(new_question)

    except SQLAlchemyError as error:
        logger.error("Database error while saving question: %s", error)
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Unable to save your question. Please try again."
        )

    logger.info(
        "Question saved successfully with ID: %s",
        new_question.id
    )

    return {
        "id": new_question.id,
        "received_question": new_question.question,
        "message": "Question saved successfully!"
    }


# ---------- Get Questions with Search and Pagination ----------

@app.get("/questions", response_model=list[QuestionResponse])
def get_questions(
    search: str | None = Query(
        default=None,
        min_length=1,
        max_length=300,
        description="Search questions using keywords"
    ),
    limit: int = Query(
        default=10,
        ge=1,
        le=100,
        description="Maximum number of questions to return"
    ),
    skip: int = Query(
        default=0,
        ge=0,
        description="Number of questions to skip"
    ),
    db: Session = Depends(get_db)
):
    query = db.query(Question)

    if search is not None:
        search = search.strip()

        if not search:
            raise HTTPException(
                status_code=422,
                detail="Search keyword cannot be empty"
            )

        query = query.filter(
            Question.question.ilike(f"%{search}%")
        )

    questions = query.order_by(
        Question.id.desc()
    ).offset(skip).limit(limit).all()

    return [
        {
            "id": question.id,
            "question": question.question,
            "created_at": question.created_at
        }
        for question in questions
    ]


# ---------- Delete Question Endpoint ----------

@app.delete(
    "/questions/{question_id}",
    response_model=DeleteQuestionResponse
)
def delete_question(
    question_id: int,
    db: Session = Depends(get_db)
):
    question = db.query(Question).filter(
        Question.id == question_id
    ).first()

    if question is None:
        raise HTTPException(
            status_code=404,
            detail="Question not found"
        )

    try:
        db.delete(question)
        db.commit()

    except SQLAlchemyError as error:
        logger.error(
            "Database error while deleting question %s: %s",
            question_id,
            error
        )
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Unable to delete the question. Please try again."
        )

    logger.info(
        "Question deleted successfully with ID: %s",
        question_id
    )

    return {
        "message": "Question deleted successfully!",
        "deleted_id": question_id
    }


# ---------- Update Question Endpoint ----------

@app.put(
    "/questions/{question_id}",
    response_model=UpdateQuestionResponse
)
def update_question(
    question_id: int,
    request: QuestionRequest,
    db: Session = Depends(get_db)
):
    question = db.query(Question).filter(
        Question.id == question_id
    ).first()

    if question is None:
        raise HTTPException(
            status_code=404,
            detail="Question not found"
        )

    try:
        question.question = request.question

        db.commit()
        db.refresh(question)

    except SQLAlchemyError as error:
        logger.error(
            "Database error while updating question %s: %s",
            question_id,
            error
        )
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Unable to update the question. Please try again."
        )

    logger.info(
        "Question updated successfully with ID: %s",
        question.id
    )

    return {
        "message": "Question updated successfully!",
        "id": question.id,
        "updated_question": question.question
    }


# ---------- Circuit Troubleshooting Endpoint ----------

@app.post("/troubleshoot", response_model=TroubleshootResponse)
def troubleshoot(request: TroubleshootRequest):

    result = troubleshoot_circuit(request.problem)

    if result == "Problem not found. Please select a supported problem.":
        raise HTTPException(
            status_code=404,
            detail=result
        )

    return {
        "problem": request.problem,
        "analysis": result
    }

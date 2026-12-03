from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field, field_validator

from app.database import engine, SessionLocal, Base
from app.models import Question
from app.troubleshooting import troubleshoot_circuit

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CircuitSage",
    description="AI-powered Electronics Circuit Assistant",
    version="1.0.0"
)


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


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
    
@app.get("/")
def home():
    return {
        "message": "Welcome to CircuitSage!",
        "status": "Application is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "project": "CircuitSage",
        "status": "Healthy",
        "message": "Backend is working properly"
    }


@app.post("/ask")
def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db)
):
    new_question = Question(question=request.question)

    db.add(new_question)
    db.commit()
    db.refresh(new_question)

    return {
        "id": new_question.id,
        "received_question": new_question.question,
        "message": "Question saved successfully!"
    }

@app.get("/questions")
def get_questions(db: Session = Depends(get_db)):
    questions = db.query(Question).order_by(
        Question.id.desc()
    ).all()

    return [
        {
            "id": question.id,
            "question": question.question,
            "created_at": question.created_at
        }
        for question in questions
    ]


@app.delete("/questions/{question_id}")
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

    db.delete(question)
    db.commit()

    return {
        "message": "Question deleted successfully!",
        "deleted_id": question_id
    }


@app.put("/questions/{question_id}")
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

    question.question = request.question


    db.commit()
    db.refresh(question)

    return {
        "message": "Question updated successfully!",
        "id": question.id,
        "updated_question": question.question
    }

@app.post("/troubleshoot")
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

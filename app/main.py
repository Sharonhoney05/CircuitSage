import os
import logging
from pathlib import Path
from datetime import datetime, timedelta, timezone

import jwt
from dotenv import load_dotenv
from jwt.exceptions import InvalidTokenError

from fastapi import FastAPI, Depends, HTTPException, Query, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from pydantic import BaseModel, Field, EmailStr, field_validator

from app.database import engine, SessionLocal, Base
from app.models import Question, User
from app.security import hash_password, verify_password
from app.troubleshooting import troubleshoot_circuit


# ---------- Environment Configuration ----------

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "").strip()

if not SECRET_KEY:
    raise RuntimeError(
        "SECRET_KEY is missing or empty. "
        "Please configure it in your .env file."
    )

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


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
    description="Rule-based Electronics Circuit Troubleshooting Assistant",
    version="1.0.0"
)

STATIC_DIR = Path(__file__).parent / "static"

app.mount(
    "/static",
    StaticFiles(directory=STATIC_DIR),
    name="static"
)

logger.info("CircuitSage application initialized successfully")


@app.get("/")
def home():
    return FileResponse(STATIC_DIR / "index.html")


@app.get("/health")
def health_check():
    return {"status": "Healthy"}


# ---------- Database Dependency ----------

def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


# ---------- Pydantic Request and Response Models ----------

class QuestionRequest(BaseModel):
    question: str = Field(
        min_length=3,
        max_length=300,
        description="Enter your electronics question"
    )

    @field_validator("question")
    @classmethod
    def validate_question(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Question cannot be empty")

        return value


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


class TroubleshootRequest(BaseModel):
    problem: str = Field(
        min_length=3,
        max_length=100,
        description="Describe your circuit problem"
    )


class TroubleshootAnalysis(BaseModel):
    status: str
    causes: list[str]
    solutions: list[str]
    safety_warning: str


class TroubleshootResponse(BaseModel):
    problem: str
    analysis: TroubleshootAnalysis


# ---------- Authentication Request and Response Models ----------

class UserRegisterRequest(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserRegisterResponse(BaseModel):
    id: int
    username: str
    email: EmailStr
    message: str


class UserLoginRequest(BaseModel):
    username_or_email: str = Field(min_length=3, max_length=255)
    password: str = Field(min_length=8, max_length=128)


class UserLoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    message: str


# ---------- Bearer Token Authentication ----------

security = HTTPBearer(auto_error=False)


# ---------- JWT Token Creation ----------

def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({"exp": expire})

    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return encoded_jwt


# ---------- JWT Token Verification ----------

def get_current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(security),
    db: Session = Depends(get_db)
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    if credentials is None:
        raise credentials_exception

    token = credentials.credentials

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        user_id = int(user_id)

    except (InvalidTokenError, ValueError, TypeError):
        raise credentials_exception

    user = db.query(User).filter(User.id == user_id).first()

    if user is None:
        raise credentials_exception

    return user


# ---------- User Registration Endpoint ----------

@app.post("/register", response_model=UserRegisterResponse)
def register_user(
    request: UserRegisterRequest,
    db: Session = Depends(get_db)
):
    existing_user = db.query(User).filter(
        (User.username == request.username) |
        (User.email == request.email)
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Username or email already registered"
        )

    new_user = User(
        username=request.username,
        email=request.email,
        hashed_password=hash_password(request.password)
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except SQLAlchemyError as error:
        logger.error("Registration database error: %s", error)
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to register user"
        )

    logger.info("New user registered with ID: %s", new_user.id)

    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
        "message": "Registration successful!"
    }


# ---------- User Login Endpoint ----------

@app.post("/login", response_model=UserLoginResponse)
def login_user(
    request: UserLoginRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(
        (User.username == request.username_or_email) |
        (User.email == request.username_or_email)
    ).first()

    if user is None or not verify_password(
        request.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username/email or password"
        )

    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    logger.info("User logged in successfully: %s", user.id)

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "message": "Login successful!"
    }


# ---------- Ask Question Endpoint ----------

@app.post("/ask", response_model=AskResponse)
def ask_question(
    request: QuestionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    try:
        new_question = Question(
            question=request.question,
            user_id=current_user.id
        )

        db.add(new_question)
        db.commit()
        db.refresh(new_question)

    except SQLAlchemyError as error:
        logger.error(
            "Database error while saving question: %s",
            error
        )
        db.rollback()

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to save your question. Please try again."
        )

    logger.info(
        "Question saved successfully with ID: %s by user ID: %s",
        new_question.id,
        current_user.id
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
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    query = db.query(Question).filter(
        Question.user_id == current_user.id
    )

    if search is not None:
        search = search.strip()

        if not search:
            raise HTTPException(
                status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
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
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    question = db.query(Question).filter(
        Question.id == question_id,
        Question.user_id == current_user.id
    ).first()

    if question is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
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
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to delete the question. Please try again."
        )

    logger.info(
        "Question deleted successfully with ID: %s by user ID: %s",
        question_id,
        current_user.id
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
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    question = db.query(Question).filter(
        Question.id == question_id,
        Question.user_id == current_user.id
    ).first()

    if question is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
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
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Unable to update the question. Please try again."
        )

    logger.info(
        "Question updated successfully with ID: %s by user ID: %s",
        question.id,
        current_user.id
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
            status_code=status.HTTP_404_NOT_FOUND,
            detail=result
        )

    return {
        "problem": request.problem,
        "analysis": result
    }

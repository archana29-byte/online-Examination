"""
Question models for exams
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class QuestionType(str, Enum):
    MULTIPLE_CHOICE = "multiple_choice"
    TRUE_FALSE = "true_false"
    SHORT_ANSWER = "short_answer"


class MCQOption(BaseModel):
    """Single option for MCQ"""
    option_id: str = Field(description="e.g., 'A', 'B', 'C', 'D'")
    text: str = Field(description="Option text")
    is_correct: bool = False


class Question(BaseModel):
    """Individual exam question"""
    question_id: int = Field(ge=1, description="Question number")
    question_type: QuestionType = QuestionType.MULTIPLE_CHOICE
    question_text: str = Field(min_length=1, description="The question")
    points: int = Field(default=1, ge=1, description="Points for correct answer")
    
    # For MCQ and True/False
    options: Optional[List[MCQOption]] = None
    
    # For short answer
    correct_answer: Optional[str] = None
    
    # Optional fields
    explanation: Optional[str] = None
    image_url: Optional[str] = None


class ExamWithQuestions(BaseModel):
    """Exam with questions included"""
    title: str
    description: Optional[str] = None
    instructions: Optional[str] = None
    duration_minutes: int = Field(ge=1)
    total_points: int = Field(default=0)
    passing_score: int = Field(default=60, ge=0, le=100)
    questions: List[Question] = Field(default_factory=list)


class StudentAnswer(BaseModel):
    """Student's answer to a question"""
    question_id: int
    selected_option: Optional[str] = None  # For MCQ: 'A', 'B', 'C', 'D'
    answer_text: Optional[str] = None  # For short answer
    time_spent_seconds: Optional[int] = None


class ExamSubmission(BaseModel):
    """Student's exam submission"""
    exam_id: str
    session_id: str
    answers: List[StudentAnswer]
    submitted_at: Optional[str] = None

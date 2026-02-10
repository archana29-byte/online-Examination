from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from datetime import datetime
from bson import ObjectId

from app.models.exam import ExamCreate, ExamUpdate, ExamResponse, ExamStatus
from app.models.session import ExamSessionCreate, ExamSessionResponse, SessionStatus
from app.models.question import Question, ExamWithQuestions
from app.core.security import get_current_user, require_admin
from app.core.database import get_collection

router = APIRouter()


@router.post("", response_model=ExamResponse, status_code=status.HTTP_201_CREATED)
async def create_exam(
    exam: ExamCreate,
    current_user: dict = Depends(require_admin)
):
    """Create a new exam (Admin only)"""
    exams = get_collection("exams")
    
    try:
        exam_dict = {
            **exam.model_dump(),
            "created_by": current_user["id"],
            "status": ExamStatus.DRAFT,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        result = await exams.insert_one(exam_dict)
        exam_dict["id"] = str(result.inserted_id)
        
        return ExamResponse(**exam_dict)
    except Exception as e:
        print(f"Error creating exam: {e}")
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=f"Validation error: {str(e)}"
        )


@router.get("", response_model=List[ExamResponse])
async def list_exams(
    status: str = None,
    current_user: dict = Depends(get_current_user)
):
    """List all exams"""
    exams = get_collection("exams")
    
    query = {}
    if status:
        query["status"] = status
    
    # Students only see active/scheduled exams
    if current_user["role"] == "student":
        query["status"] = {"$in": [ExamStatus.SCHEDULED, ExamStatus.ACTIVE]}
    
    exam_list = []
    try:
        async for exam in exams.find(query):
            exam["id"] = str(exam.pop("_id"))
            exam_list.append(ExamResponse(**exam))
    except Exception as e:
        print(f"Error listing exams: {e}")
        print(f"Problematic exam data: {exam if 'exam' in locals() else 'No exam data'}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error loading exams: {str(e)}"
        )
    
    return exam_list


@router.get("/{exam_id}", response_model=ExamResponse)
async def get_exam(
    exam_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get exam details"""
    exams = get_collection("exams")
    
    exam = await exams.find_one({"_id": ObjectId(exam_id)})
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    
    exam["id"] = str(exam.pop("_id"))
    return ExamResponse(**exam)


@router.put("/{exam_id}", response_model=ExamResponse)
async def update_exam(
    exam_id: str,
    exam_update: ExamUpdate,
    current_user: dict = Depends(require_admin)
):
    """Update exam (Admin only)"""
    exams = get_collection("exams")
    
    update_data = {k: v for k, v in exam_update.model_dump(exclude_unset=True).items() if v is not None}
    update_data["updated_at"] = datetime.utcnow()
    
    result = await exams.find_one_and_update(
        {"_id": ObjectId(exam_id)},
        {"$set": update_data},
        return_document=True
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    
    result["id"] = str(result.pop("_id"))
    return ExamResponse(**result)


@router.post("/{exam_id}/start", response_model=ExamSessionResponse)
async def start_exam_session(
    exam_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Start an exam session"""
    exams = get_collection("exams")
    sessions = get_collection("exam_sessions")
    
    # Verify exam exists and is active
    exam = await exams.find_one({"_id": ObjectId(exam_id)})
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    
    if exam["status"] != ExamStatus.ACTIVE:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Exam is not currently active"
        )
    
    # Check if session already exists
    existing_session = await sessions.find_one({
        "exam_id": exam_id,
        "user_id": current_user["id"]
    })
    
    if existing_session and existing_session["status"] in [SessionStatus.ACTIVE, SessionStatus.COMPLETED]:
        existing_session["id"] = str(existing_session.pop("_id"))
        return ExamSessionResponse(**existing_session)
    
    # Create new session
    session_dict = {
        "exam_id": exam_id,
        "user_id": current_user["id"],
        "status": SessionStatus.ACTIVE,
        "started_at": datetime.utcnow(),
        "violation_count": 0,
        "browser_info": {},
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    
    result = await sessions.insert_one(session_dict)
    session_dict["id"] = str(result.inserted_id)
    
    return ExamSessionResponse(**session_dict)


@router.delete("/{exam_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_exam(
    exam_id: str,
    current_user: dict = Depends(require_admin)
):
    """Delete exam (Admin only)"""
    exams = get_collection("exams")
    
    result = await exams.delete_one({"_id": ObjectId(exam_id)})
    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    
    return None


@router.post("/{exam_id}/questions", status_code=status.HTTP_200_OK)
async def add_questions_to_exam(
    exam_id: str,
    questions: List[Question],
    current_user: dict = Depends(require_admin)
):
    """Add or update questions in an exam (Admin only)"""
    exams = get_collection("exams")
    
    # Verify exam exists
    exam = await exams.find_one({"_id": ObjectId(exam_id)})
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    
    # Convert questions to dict
    questions_data = [q.model_dump() for q in questions]
    
    # Calculate total points
    total_points = sum(q.points for q in questions)
    
    # Update exam with questions
    result = await exams.find_one_and_update(
        {"_id": ObjectId(exam_id)},
        {
            "$set": {
                "questions": questions_data,
                "total_points": total_points,
                "updated_at": datetime.utcnow()
            }
        },
        return_document=True
    )
    
    return {
        "message": "Questions added successfully",
        "exam_id": exam_id,
        "questions_count": len(questions),
        "total_points": total_points
    }


@router.get("/{exam_id}/questions", response_model=List[Question])
async def get_exam_questions(
    exam_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get all questions for an exam"""
    exams = get_collection("exams")
    
    exam = await exams.find_one({"_id": ObjectId(exam_id)})
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    
    questions = exam.get("questions", [])
    return [Question(**q) for q in questions]


@router.put("/{exam_id}/questions/{question_id}", status_code=status.HTTP_200_OK)
async def update_question(
    exam_id: str,
    question_id: int,
    question: Question,
    current_user: dict = Depends(require_admin)
):
    """Update a specific question in an exam (Admin only)"""
    exams = get_collection("exams")
    
    # Verify exam exists
    exam = await exams.find_one({"_id": ObjectId(exam_id)})
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    
    # Find and update the specific question
    questions = exam.get("questions", [])
    question_found = False
    
    for i, q in enumerate(questions):
        if q.get("question_id") == question_id:
            questions[i] = question.model_dump()
            question_found = True
            break
    
    if not question_found:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Question {question_id} not found in exam"
        )
    
    # Recalculate total points
    total_points = sum(q.get("points", 0) for q in questions)
    
    # Update exam
    await exams.update_one(
        {"_id": ObjectId(exam_id)},
        {
            "$set": {
                "questions": questions,
                "total_points": total_points,
                "updated_at": datetime.utcnow()
            }
        }
    )
    
    return {
        "message": f"Question {question_id} updated successfully",
        "exam_id": exam_id,
        "question_id": question_id
    }


@router.delete("/{exam_id}/questions/{question_id}", status_code=status.HTTP_200_OK)
async def delete_question(
    exam_id: str,
    question_id: int,
    current_user: dict = Depends(require_admin)
):
    """Delete a specific question from an exam (Admin only)"""
    exams = get_collection("exams")
    
    # Verify exam exists
    exam = await exams.find_one({"_id": ObjectId(exam_id)})
    if not exam:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exam not found"
        )
    
    # Remove the question
    questions = exam.get("questions", [])
    questions = [q for q in questions if q.get("question_id") != question_id]
    
    # Recalculate total points
    total_points = sum(q.get("points", 0) for q in questions)
    
    # Update exam
    await exams.update_one(
        {"_id": ObjectId(exam_id)},
        {
            "$set": {
                "questions": questions,
                "total_points": total_points,
                "updated_at": datetime.utcnow()
            }
        }
    )
    
    return {
        "message": f"Question {question_id} deleted successfully",
        "exam_id": exam_id,
        "remaining_questions": len(questions)
    }


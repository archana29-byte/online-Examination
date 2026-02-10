from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import List, Optional
from datetime import datetime
from bson import ObjectId

from app.models.violation import ViolationResponse, ViolationReview, ReviewStatus
from app.models.evidence import EvidenceResponse
from app.core.security import require_admin
from app.core.database import get_collection

router = APIRouter()


@router.get("/violations", response_model=List[ViolationResponse])
async def list_violations(
    review_status: Optional[str] = Query(None),
    severity: Optional[str] = Query(None),
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(require_admin)
):
    """List all violations (Admin only)"""
    violations = get_collection("violations")
    
    query = {}
    if review_status:
        query["review_status"] = review_status
    if severity:
        query["severity"] = severity
    
    violation_list = []
    async for violation in violations.find(query).skip(skip).limit(limit).sort("timestamp", -1):
        violation["id"] = str(violation.pop("_id"))
        violation_list.append(ViolationResponse(**violation))
    
    return violation_list


@router.get("/violations/{violation_id}", response_model=dict)
async def get_violation_details(
    violation_id: str,
    current_user: dict = Depends(require_admin)
):
    """Get detailed violation information with evidence (Admin only)"""
    violations = get_collection("violations")
    evidence_collection = get_collection("evidence")
    sessions = get_collection("exam_sessions")
    users = get_collection("users")
    exams = get_collection("exams")
    
    # Get violation
    violation = await violations.find_one({"_id": ObjectId(violation_id)})
    if not violation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Violation not found"
        )
    
    # Get session
    session = await sessions.find_one({"_id": ObjectId(violation["session_id"])})
    
    # Get user
    user = None
    if session:
        user = await users.find_one({"_id": ObjectId(session["user_id"])})
    
    # Get exam
    exam = None
    if session:
        exam = await exams.find_one({"_id": ObjectId(session["exam_id"])})
    
    # Get evidence
    evidence_list = []
    for evidence_id in violation.get("evidence_ids", []):
        evidence = await evidence_collection.find_one({"_id": ObjectId(evidence_id)})
        if evidence:
            evidence["id"] = str(evidence.pop("_id"))
            evidence["storage_url"] = f"/evidence/{session['_id']}/{evidence['file_path'].split('/')[-1]}"
            evidence_list.append(evidence)
    
    violation["id"] = str(violation.pop("_id"))
    
    return {
        "violation": ViolationResponse(**violation),
        "evidence": evidence_list,
        "session": {
            "id": str(session["_id"]) if session else None,
            "status": session.get("status") if session else None,
            "started_at": session.get("started_at") if session else None
        },
        "student": {
            "id": str(user["_id"]) if user else None,
            "full_name": user.get("full_name") if user else None,
            "email": user.get("email") if user else None
        },
        "exam": {
            "id": str(exam["_id"]) if exam else None,
            "title": exam.get("title") if exam else None
        }
    }


@router.put("/violations/{violation_id}/review", response_model=ViolationResponse)
async def review_violation(
    violation_id: str,
    review: ViolationReview,
    current_user: dict = Depends(require_admin)
):
    """Review a violation (Admin only)"""
    violations = get_collection("violations")
    
    update_data = {
        "review_status": review.review_status,
        "reviewed_by": current_user["id"],
        "reviewed_at": datetime.utcnow()
    }
    
    if review.review_notes:
        update_data["review_notes"] = review.review_notes
    
    result = await violations.find_one_and_update(
        {"_id": ObjectId(violation_id)},
        {"$set": update_data},
        return_document=True
    )
    
    if not result:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Violation not found"
        )
    
    result["id"] = str(result.pop("_id"))
    return ViolationResponse(**result)


@router.get("/statistics")
async def get_statistics(
    exam_id: Optional[str] = None,
    current_user: dict = Depends(require_admin)
):
    """Get violation statistics (Admin only)"""
    violations = get_collection("violations")
    sessions = get_collection("exam_sessions")
    
    # Build query
    query = {}
    if exam_id:
        # Get sessions for this exam
        session_ids = []
        async for session in sessions.find({"exam_id": exam_id}):
            session_ids.append(str(session["_id"]))
        query["session_id"] = {"$in": session_ids}
    
    # Count violations by type
    pipeline = [
        {"$match": query},
        {"$group": {
            "_id": "$violation_type",
            "count": {"$sum": 1}
        }}
    ]
    
    violation_counts = {}
    async for result in violations.aggregate(pipeline):
        violation_counts[result["_id"]] = result["count"]
    
    # Count by severity
    pipeline = [
        {"$match": query},
        {"$group": {
            "_id": "$severity",
            "count": {"$sum": 1}
        }}
    ]
    
    severity_counts = {}
    async for result in violations.aggregate(pipeline):
        severity_counts[result["_id"]] = result["count"]
    
    # Count by review status
    pipeline = [
        {"$match": query},
        {"$group": {
            "_id": "$review_status",
            "count": {"$sum": 1}
        }}
    ]
    
    review_counts = {}
    async for result in violations.aggregate(pipeline):
        review_counts[result["_id"]] = result["count"]
    
    total_violations = await violations.count_documents(query)
    
    return {
        "total_violations": total_violations,
        "by_type": violation_counts,
        "by_severity": severity_counts,
        "by_review_status": review_counts
    }


@router.get("/sessions")
async def list_exam_sessions(
    exam_id: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    current_user: dict = Depends(require_admin)
):
    """List all exam sessions (Admin only)"""
    sessions = get_collection("exam_sessions")
    users = get_collection("users")
    
    query = {}
    if exam_id:
        query["exam_id"] = exam_id
    
    session_list = []
    async for session in sessions.find(query).skip(skip).limit(limit).sort("started_at", -1):
        # Get user info
        user = await users.find_one({"_id": ObjectId(session["user_id"])})
        
        session_list.append({
            "id": str(session["_id"]),
            "exam_id": session["exam_id"],
            "status": session["status"],
            "started_at": session.get("started_at"),
            "completed_at": session.get("completed_at"),
            "violation_count": session.get("violation_count", 0),
            "student": {
                "id": str(user["_id"]) if user else None,
                "full_name": user.get("full_name") if user else None,
                "email": user.get("email") if user else None
            }
        })
    
    return session_list

from fastapi import APIRouter, HTTPException, status, Depends, UploadFile, File
from typing import List
from datetime import datetime
from bson import ObjectId
import os
import uuid

from app.models.violation import ViolationCreate, ViolationResponse, ViolationType, Severity
from app.models.evidence import EvidenceCreate, EvidenceResponse, EvidenceType
from app.core.security import get_current_user
from app.core.database import get_collection
from app.core.config import settings
from app.services.ai_detection.detector import ai_detector

router = APIRouter()


@router.post("/analyze-frame")
async def analyze_frame(
    file: UploadFile = File(...),
    session_id: str = None,
    current_user: dict = Depends(get_current_user)
):
    """Analyze a video frame for violations"""
    
    if not session_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Session ID required"
        )
    
    # Verify session exists and belongs to user
    sessions = get_collection("exam_sessions")
    session = await sessions.find_one({
        "_id": ObjectId(session_id),
        "user_id": current_user["id"]
    })
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found"
        )
    
    # Read image data
    image_data = await file.read()
    
    # Analyze frame with AI
    analysis_results = ai_detector.analyze_frame(image_data)
    
    # Process violations
    violations_created = []
    
    for violation_data in analysis_results.get("violations", []):
        # Create violation record
        violation = await create_violation(
            session_id=session_id,
            violation_type=violation_data["type"],
            severity=violation_data["severity"],
            description=violation_data["description"],
            metadata=analysis_results.get("detections", {})
        )
        
        # Save evidence (frame screenshot)
        evidence = await save_evidence(
            violation_id=violation["id"],
            session_id=session_id,
            image_data=image_data,
            evidence_type=EvidenceType.WEBCAM_FRAME
        )
        
        violations_created.append(violation)
    
    # Update session violation count
    await sessions.update_one(
        {"_id": ObjectId(session_id)},
        {
            "$inc": {"violation_count": len(violations_created)},
            "$set": {"updated_at": datetime.utcnow()}
        }
    )
    
    return {
        "analysis": analysis_results,
        "violations_created": violations_created
    }


@router.post("/report-violation")
async def report_browser_violation(
    session_id: str,
    violation_type: str,
    description: str = None,
    metadata: dict = None,
    current_user: dict = Depends(get_current_user)
):
    """Report a browser-based violation (tab switch, window blur, etc.)"""
    
    # Verify session
    sessions = get_collection("exam_sessions")
    session = await sessions.find_one({
        "_id": ObjectId(session_id),
        "user_id": current_user["id"]
    })
    
    if not session:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Session not found"
        )
    
    # Determine severity based on violation type
    severity_map = {
        "tab_switch": Severity.HIGH,
        "window_blur": Severity.MEDIUM,
        "fullscreen_exit": Severity.HIGH,
        "mobile_detected": Severity.CRITICAL,
        "copy_paste": Severity.MEDIUM,
        "right_click": Severity.LOW,
        "console_open": Severity.HIGH
    }
    
    severity = severity_map.get(violation_type, Severity.MEDIUM)
    
    # Create violation
    violation = await create_violation(
        session_id=session_id,
        violation_type=violation_type,
        severity=severity,
        description=description or f"Browser violation: {violation_type}",
        metadata=metadata or {}
    )
    
    # Update session violation count
    await sessions.update_one(
        {"_id": ObjectId(session_id)},
        {
            "$inc": {"violation_count": 1},
            "$set": {"updated_at": datetime.utcnow()}
        }
    )
    
    return violation


@router.get("/session/{session_id}/violations", response_model=List[ViolationResponse])
async def get_session_violations(
    session_id: str,
    current_user: dict = Depends(get_current_user)
):
    """Get all violations for a session"""
    
    violations = get_collection("violations")
    
    violation_list = []
    async for violation in violations.find({"session_id": session_id}):
        violation["id"] = str(violation.pop("_id"))
        violation_list.append(ViolationResponse(**violation))
    
    return violation_list


async def create_violation(
    session_id: str,
    violation_type: str,
    severity: str,
    description: str,
    metadata: dict
) -> dict:
    """Helper function to create a violation record"""
    violations = get_collection("violations")
    
    violation_dict = {
        "session_id": session_id,
        "violation_type": violation_type,
        "severity": severity,
        "description": description,
        "metadata": metadata,
        "timestamp": datetime.utcnow(),
        "review_status": "pending",
        "evidence_ids": []
    }
    
    result = await violations.insert_one(violation_dict)
    violation_dict["id"] = str(result.inserted_id)
    
    return violation_dict


async def save_evidence(
    violation_id: str,
    session_id: str,
    image_data: bytes,
    evidence_type: EvidenceType
) -> dict:
    """Helper function to save evidence file"""
    evidence_collection = get_collection("evidence")
    
    # Generate unique filename
    file_ext = ".jpg"
    filename = f"{uuid.uuid4()}{file_ext}"
    
    # Create session directory
    session_dir = os.path.join(settings.EVIDENCE_STORAGE_PATH, session_id)
    os.makedirs(session_dir, exist_ok=True)
    
    file_path = os.path.join(session_dir, filename)
    
    # Save file
    with open(file_path, "wb") as f:
        f.write(image_data)
    
    file_size = len(image_data)
    
    # Create evidence record
    evidence_dict = {
        "violation_id": violation_id,
        "session_id": session_id,
        "evidence_type": evidence_type,
        "file_path": file_path,
        "file_size": file_size,
        "metadata": {},
        "created_at": datetime.utcnow()
    }
    
    result = await evidence_collection.insert_one(evidence_dict)
    evidence_dict["id"] = str(result.inserted_id)
    
    # Update violation with evidence ID
    violations = get_collection("violations")
    await violations.update_one(
        {"_id": ObjectId(violation_id)},
        {"$push": {"evidence_ids": str(result.inserted_id)}}
    )
    
    return evidence_dict

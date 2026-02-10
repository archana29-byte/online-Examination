from pydantic import BaseModel, Field
from typing import Optional, Dict, List
from datetime import datetime
from enum import Enum


class ViolationType(str, Enum):
    NO_FACE_DETECTED = "no_face_detected"
    MULTIPLE_FACES = "multiple_faces"
    LOOKING_AWAY = "looking_away"
    EXCESSIVE_MOVEMENT = "excessive_movement"
    TAB_SWITCH = "tab_switch"
    WINDOW_BLUR = "window_blur"
    MOBILE_DETECTED = "mobile_detected"
    FULLSCREEN_EXIT = "fullscreen_exit"
    COPY_PASTE = "copy_paste"
    RIGHT_CLICK = "right_click"
    CONSOLE_OPEN = "console_open"


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class ReviewStatus(str, Enum):
    PENDING = "pending"
    REVIEWED = "reviewed"
    DISMISSED = "dismissed"
    CONFIRMED = "confirmed"


class ViolationBase(BaseModel):
    session_id: str
    violation_type: ViolationType
    severity: Severity = Severity.MEDIUM
    description: Optional[str] = None
    metadata: Optional[Dict] = None


class ViolationCreate(ViolationBase):
    pass


class ViolationResponse(ViolationBase):
    id: str
    timestamp: datetime
    review_status: ReviewStatus
    reviewed_by: Optional[str] = None
    reviewed_at: Optional[datetime] = None
    review_notes: Optional[str] = None
    evidence_ids: List[str] = []
    
    class Config:
        from_attributes = True


class ViolationReview(BaseModel):
    review_status: ReviewStatus
    review_notes: Optional[str] = None


class ViolationInDB(ViolationBase):
    id: str
    timestamp: datetime
    review_status: ReviewStatus
    reviewed_by: Optional[str] = None
    reviewed_at: Optional[datetime] = None
    review_notes: Optional[str] = None
    evidence_ids: List[str] = []

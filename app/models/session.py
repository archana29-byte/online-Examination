from pydantic import BaseModel, Field
from typing import Optional, Dict
from datetime import datetime
from enum import Enum


class SessionStatus(str, Enum):
    WAITING = "waiting"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    TERMINATED = "terminated"


class ExamSessionBase(BaseModel):
    exam_id: str
    user_id: str


class ExamSessionCreate(ExamSessionBase):
    pass


class ExamSessionResponse(ExamSessionBase):
    id: str
    status: SessionStatus
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    violation_count: int = 0
    browser_info: Optional[Dict] = None
    
    class Config:
        from_attributes = True


class ExamSessionInDB(ExamSessionBase):
    id: str
    status: SessionStatus
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    violation_count: int = 0
    browser_info: Optional[Dict] = None
    created_at: datetime
    updated_at: datetime

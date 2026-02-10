from pydantic import BaseModel, Field, field_validator
from typing import Optional, List, Dict
from datetime import datetime
from enum import Enum


class ExamStatus(str, Enum):
    DRAFT = "draft"
    SCHEDULED = "scheduled"
    ACTIVE = "active"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class ExamSettings(BaseModel):
    duration_minutes: int = Field(ge=1, description="Exam duration in minutes")
    enable_face_detection: bool = True
    enable_multiple_face_detection: bool = True
    enable_head_movement_detection: bool = True
    enable_eye_tracking: bool = True
    enable_tab_switching_detection: bool = True
    enable_mobile_detection: bool = True
    max_violations_allowed: int = Field(default=10, ge=0)
    auto_submit_on_violations: bool = False


class ExamBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = None
    instructions: Optional[str] = None
    start_time: datetime
    end_time: datetime
    settings: ExamSettings

    @field_validator('start_time', 'end_time', mode='before')
    @classmethod
    def parse_datetime(cls, v):
        if isinstance(v, str):
            return datetime.fromisoformat(v.replace('Z', '+00:00'))
        return v


class ExamCreate(ExamBase):
    pass


class ExamUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    instructions: Optional[str] = None
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    settings: Optional[ExamSettings] = None
    status: Optional[ExamStatus] = None


class ExamResponse(ExamBase):
    id: str
    created_by: str
    status: ExamStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ExamInDB(ExamBase):
    id: str
    created_by: str
    status: ExamStatus
    created_at: datetime
    updated_at: datetime

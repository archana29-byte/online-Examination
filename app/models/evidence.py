from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum


class EvidenceType(str, Enum):
    SCREENSHOT = "screenshot"
    VIDEO_CLIP = "video_clip"
    WEBCAM_FRAME = "webcam_frame"
    SCREEN_RECORDING = "screen_recording"


class EvidenceBase(BaseModel):
    violation_id: str
    session_id: str
    evidence_type: EvidenceType
    file_path: str
    file_size: int
    metadata: Optional[dict] = None


class EvidenceCreate(EvidenceBase):
    pass


class EvidenceResponse(EvidenceBase):
    id: str
    created_at: datetime
    storage_url: Optional[str] = None
    
    class Config:
        from_attributes = True


class EvidenceInDB(EvidenceBase):
    id: str
    created_at: datetime

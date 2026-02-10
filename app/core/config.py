from pydantic_settings import BaseSettings
from pydantic import field_validator
from typing import List, Union


class Settings(BaseSettings):
    # Database
    DATABASE_URL: str = "mongodb://localhost:27017/proctoring"
    
    # JWT
    JWT_SECRET: str = "your-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # Environment
    ENVIRONMENT: str = "development"
    
    # CORS
    CORS_ORIGINS: Union[List[str], str] = "http://localhost:3000"
    
    @field_validator('CORS_ORIGINS', mode='before')
    @classmethod
    def parse_cors_origins(cls, v):
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v
    
    # Evidence Storage
    EVIDENCE_STORAGE_PATH: str = "./evidence"
    MAX_UPLOAD_SIZE: int = 10485760  # 10MB
    
    # AWS S3 (Optional)
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_S3_BUCKET: str = ""
    AWS_REGION: str = "us-east-1"
    
    # AI Detection Thresholds
    FACE_DETECTION_CONFIDENCE: float = 0.4  # 40% - More lenient face detection
    MULTIPLE_FACE_THRESHOLD: int = 2
    HEAD_MOVEMENT_THRESHOLD: float = 45.0  # Increased tolerance for head movement
    LOOKING_AWAY_THRESHOLD: float = 60.0  # Increased tolerance for looking away
    VIOLATION_COOLDOWN_SECONDS: int = 10  # Longer cooldown between violations
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()

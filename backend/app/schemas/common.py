from pydantic import BaseModel
from typing import Any, Optional, List, Dict
from datetime import datetime

class APIResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None
    timestamp: datetime = datetime.utcnow()

class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int
    page: int
    page_size: int
    has_more: bool

class ErrorResponse(BaseModel):
    detail: str
    status_code: int
    timestamp: datetime = datetime.utcnow()

class MetaData(BaseModel):
    request_id: Optional[str] = None
    processing_time_ms: float
    version: str = "1.0.0"

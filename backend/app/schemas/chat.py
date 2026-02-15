from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class MessageCreate(BaseModel):
    content: str
    language: Optional[str] = "en"

class MessageResponse(BaseModel):
    id: str
    role: str
    content: str
    tokens_used: Optional[int] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

class ConversationCreate(BaseModel):
    title: str
    conversation_type: Optional[str] = "general"
    language: Optional[str] = "en"

class ConversationResponse(BaseModel):
    id: str
    title: str
    conversation_type: str
    language: str
    message_count: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

class ChatResponse(BaseModel):
    success: bool
    message: str
    response: str
    tokens_used: int
    timestamp: datetime

class ChatHistory(BaseModel):
    conversation_id: str
    messages: List[MessageResponse]
    total_messages: int

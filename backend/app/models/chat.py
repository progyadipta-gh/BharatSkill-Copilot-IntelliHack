from sqlalchemy import Column, String, Text, DateTime, Integer, Enum as SQLEnum, ForeignKey
from app.database.base import Base

from datetime import datetime
import enum



class ConversationTypeEnum(str, enum.Enum):
    GENERAL = "general"
    CODING = "coding"
    EXAM = "exam"
    CAREER = "career"

class ConversationModel(Base):
    __tablename__ = "conversations"
    
    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), ForeignKey("users.id"))
    title = Column(String(255))
    conversation_type = Column(SQLEnum(ConversationTypeEnum), default=ConversationTypeEnum.GENERAL)
    language = Column(String(10), default="en")
    message_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Conversation {self.title}>"

class MessageModel(Base):
    __tablename__ = "messages"
    
    id = Column(String(36), primary_key=True)
    conversation_id = Column(String(36), ForeignKey("conversations.id"))
    user_id = Column(String(36), ForeignKey("users.id"))
    role = Column(String(50))  # "user" or "assistant"
    content = Column(Text)
    tokens_used = Column(Integer)
    meta_data = Column(Text)  # JSON string for additional data
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<Message {self.role} in {self.conversation_id}>"

class ChatSessionModel(Base):
    __tablename__ = "chat_sessions"
    
    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), ForeignKey("users.id"))
    conversation_id = Column(String(36), ForeignKey("conversations.id"))
    is_active = Column(String(10), default="true")
    last_activity = Column(DateTime, default=datetime.utcnow)
    total_tokens = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f"<ChatSession {self.id}>"

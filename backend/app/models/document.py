from sqlalchemy import Column, String, Text, DateTime, Float, JSON
from app.database.base import Base

from datetime import datetime



class DocumentModel(Base):
    __tablename__ = "documents"
    
    id = Column(String(36), primary_key=True)
    title = Column(String(255))
    content = Column(Text)
    source = Column(String(255))  # Course, material, etc
    topic = Column(String(255))
    language = Column(String(10), default="en")
    embedding = Column(JSON)  # Store embedding vector
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Document {self.title}>"

class KnowledgeBaseEntry(Base):
    __tablename__ = "knowledge_base"
    
    id = Column(String(36), primary_key=True)
    question = Column(Text)
    answer = Column(Text)
    category = Column(String(255))
    topic = Column(String(255))
    relevance_score = Column(Float)
    embedding = Column(JSON)
    language = Column(String(10), default="en")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<KnowledgeEntry {self.id}>"

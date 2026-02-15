from pydantic import BaseModel
from typing import List, Optional

class DocumentMetadata(BaseModel):
    id: str
    title: str
    content: str
    source: str
    topic: str
    similarity: float

class QAPair(BaseModel):
    question: str
    answer: str
    category: str
    similarity: float

class RAGQuery(BaseModel):
    query: str
    language: Optional[str] = "en"
    topic: Optional[str] = None
    top_k: Optional[int] = 3

class RAGResponse(BaseModel):
    success: bool
    query: str
    documents: List[DocumentMetadata]
    qa_pairs: List[QAPair]
    generated_response: Optional[str] = None

class DocumentUpload(BaseModel):
    title: str
    content: str
    source: str
    topic: str
    language: Optional[str] = "en"

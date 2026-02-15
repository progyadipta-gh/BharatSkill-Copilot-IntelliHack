from typing import List, Dict, Tuple
from sqlalchemy.orm import Session
from app.models.document import DocumentModel, KnowledgeBaseEntry
from app.services.llm.service import LLMService
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import logging

logger = logging.getLogger(__name__)

class RAGRetriever:
    def __init__(self, db: Session, llm_service: LLMService):
        self.db = db
        self.llm_service = llm_service
    
    async def retrieve_relevant_documents(
        self,
        query: str,
        language: str = "en",
        top_k: int = 3
    ) -> List[Dict]:
        """Retrieve most relevant documents for a query."""
        try:
            # Get query embedding
            query_embedding = await self.llm_service.get_embeddings(query)
            
            # Retrieve all documents in target language
            documents = self.db.query(DocumentModel).filter(
                DocumentModel.language == language
            ).all()
            
            if not documents:
                return []
            
            # Calculate similarity scores
            similarities = []
            for doc in documents:
                if doc.embedding:
                    try:
                        doc_embedding = doc.embedding if isinstance(doc.embedding, list) else eval(doc.embedding)
                        similarity = cosine_similarity(
                            [query_embedding],
                            [doc_embedding]
                        )[0][0]
                        similarities.append((doc, similarity))
                    except:
                        continue
            
            # Sort by similarity and return top-k
            similarities.sort(key=lambda x: x[1], reverse=True)
            top_docs = similarities[:top_k]
            
            return [
                {
                    "id": doc.id,
                    "title": doc.title,
                    "content": doc.content,
                    "source": doc.source,
                    "topic": doc.topic,
                    "similarity": float(score)
                }
                for doc, score in top_docs
            ]
        except Exception as e:
            logger.error(f"Document retrieval error: {str(e)}")
            return []
    
    async def retrieve_qa_pairs(
        self,
        query: str,
        topic: str = None,
        language: str = "en",
        top_k: int = 3
    ) -> List[Dict]:
        """Retrieve relevant Q&A pairs from knowledge base."""
        try:
            query_embedding = await self.llm_service.get_embeddings(query)
            
            # Query knowledge base
            q = self.db.query(KnowledgeBaseEntry).filter(
                KnowledgeBaseEntry.language == language
            )
            
            if topic:
                q = q.filter(KnowledgeBaseEntry.topic == topic)
            
            entries = q.all()
            
            if not entries:
                return []
            
            # Calculate similarities
            similarities = []
            for entry in entries:
                if entry.embedding:
                    try:
                        entry_embedding = entry.embedding if isinstance(entry.embedding, list) else eval(entry.embedding)
                        similarity = cosine_similarity(
                            [query_embedding],
                            [entry_embedding]
                        )[0][0]
                        similarities.append((entry, similarity))
                    except:
                        continue
            
            similarities.sort(key=lambda x: x[1], reverse=True)
            top_entries = similarities[:top_k]
            
            return [
                {
                    "question": entry.question,
                    "answer": entry.answer,
                    "category": entry.category,
                    "similarity": float(score)
                }
                for entry, score in top_entries
            ]
        except Exception as e:
            logger.error(f"QA retrieval error: {str(e)}")
            return []

class DocumentIndexer:
    def __init__(self, db: Session, llm_service: LLMService):
        self.db = db
        self.llm_service = llm_service
    
    async def index_document(self, doc_data: Dict) -> str:
        """Index a new document."""
        try:
            # Generate embedding
            embedding = await self.llm_service.get_embeddings(doc_data.get("content", ""))
            
            doc_id = doc_data.get("id", str(np.random.random()))
            
            document = DocumentModel(
                id=doc_id,
                title=doc_data.get("title"),
                content=doc_data.get("content"),
                source=doc_data.get("source"),
                topic=doc_data.get("topic"),
                language=doc_data.get("language", "en"),
                embedding=embedding
            )
            
            self.db.add(document)
            self.db.commit()
            
            return doc_id
        except Exception as e:
            logger.error(f"Document indexing error: {str(e)}")
            raise

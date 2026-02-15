from typing import List, Optional, Dict
from sqlalchemy.orm import Session
from app.models.chat import ConversationModel, MessageModel, ChatSessionModel
from app.models.user import UserModel
from app.services.llm.service import LLMService
from app.services.llm.base import Message
from app.services.llm.prompts import get_system_prompt
from app.services.rag.retriever import RAGRetriever
from app.config import settings
import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class ChatManager:
    def __init__(self, db: Session, llm_service: LLMService):
        self.db = db
        self.llm_service = llm_service
        self.rag_retriever = RAGRetriever(db, llm_service)
    
    async def create_conversation(
        self,
        user: UserModel,
        title: str,
        conversation_type: str = "general"
    ) -> ConversationModel:
        """Create a new conversation."""
        conversation = ConversationModel(
            id=str(uuid.uuid4()),
            user_id=user.id,
            title=title,
            conversation_type=conversation_type,
            language=user.language
        )
        self.db.add(conversation)
        self.db.commit()
        return conversation
    
    async def process_message(
        self,
        user: UserModel,
        conversation: ConversationModel,
        user_message: str,
        use_rag: bool = True
    ) -> Dict:
        """Process user message and generate response."""
        try:
            # Store user message
            user_msg_id = str(uuid.uuid4())
            user_msg = MessageModel(
                id=user_msg_id,
                conversation_id=conversation.id,
                user_id=user.id,
                role="user",
                content=user_message,
                tokens_used=self.llm_service.provider.estimate_tokens(user_message)
            )
            self.db.add(user_msg)
            self.db.commit()
            
            # Get conversation history
            history = self._get_conversation_history(conversation.id)
            
            # Get relevant documents if RAG is enabled
            context = ""
            if use_rag:
                documents = await self.rag_retriever.retrieve_relevant_documents(
                    user_message,
                    language=conversation.language,
                    top_k=3
                )
                if documents:
                    context = "\n\nRelevant information:\n"
                    for doc in documents:
                        context += f"- {doc['title']}: {doc['content'][:500]}...\n"
            
            # Get system prompt
            system_prompt = get_system_prompt(conversation.conversation_type, conversation.language)
            
            # Prepare messages for LLM
            messages = [Message("system", system_prompt)]
            
            # Add context if available
            if context:
                messages.append(Message("system", f"Context information:\n{context}"))
            
            # Add conversation history
            for msg in history:
                messages.append(Message(msg["role"], msg["content"]))
            
            # Get LLM response
            response = await self.llm_service.chat_completion(
                messages=messages,
                temperature=settings.TEMPERATURE,
                max_tokens=settings.MAX_TOKENS
            )
            
            # Store assistant message
            assistant_msg_id = str(uuid.uuid4())
            assistant_msg = MessageModel(
                id=assistant_msg_id,
                conversation_id=conversation.id,
                user_id=user.id,
                role="assistant",
                content=response.content,
                tokens_used=response.tokens_used
            )
            self.db.add(assistant_msg)
            
            # Update conversation
            conversation.message_count += 2
            conversation.updated_at = datetime.utcnow()
            
            self.db.commit()
            
            return {
                "user_message_id": user_msg_id,
                "assistant_message_id": assistant_msg_id,
                "response": response.content,
                "tokens_used": response.tokens_used,
                "context_used": bool(context)
            }
        except Exception as e:
            logger.error(f"Message processing error: {str(e)}")
            raise
    
    def _get_conversation_history(self, conversation_id: str, limit: int = None) -> List[Dict]:
        """Get conversation history."""
        if limit is None:
            limit = settings.MAX_CHAT_HISTORY
        
        messages = self.db.query(MessageModel).filter(
            MessageModel.conversation_id == conversation_id
        ).order_by(MessageModel.created_at).limit(limit).all()
        
        return [
            {
                "role": msg.role,
                "content": msg.content
            }
            for msg in messages
        ]
    
    def get_conversations(self, user_id: str) -> List[ConversationModel]:
        """Get all conversations for a user."""
        return self.db.query(ConversationModel).filter(
            ConversationModel.user_id == user_id
        ).order_by(ConversationModel.updated_at.desc()).all()
    
    def get_conversation_messages(
        self,
        conversation_id: str,
        limit: int = 50
    ) -> List[MessageModel]:
        """Get messages in a conversation."""
        return self.db.query(MessageModel).filter(
            MessageModel.conversation_id == conversation_id
        ).order_by(MessageModel.created_at).limit(limit).all()
    
    def delete_conversation(self, conversation_id: str):
        """Delete a conversation."""
        messages = self.db.query(MessageModel).filter(
            MessageModel.conversation_id == conversation_id
        ).delete()
        
        conversation = self.db.query(ConversationModel).filter(
            ConversationModel.id == conversation_id
        ).delete()
        
        self.db.commit()

def get_chat_manager(db: Session) -> ChatManager:
    from app.services.llm.service import get_llm_service
    return ChatManager(db, get_llm_service())

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
import logging

from app.database import get_db
from app.models.user import UserModel
from app.models.chat import ConversationModel
from app.core.dependencies import get_current_user

from app.schemas.common import APIResponse
from app.schemas.chat import MessageCreate, ConversationCreate, ChatResponse

from app.services.chat.manager import ChatManager
from app.services.llm.service import get_llm_service


logger = logging.getLogger(__name__)
router = APIRouter()


# -----------------------------
# Dependency
# -----------------------------
def get_chat_manager(
    db: Session = Depends(get_db)
):
    return ChatManager(db, get_llm_service())


# -----------------------------
# Get Conversations
# -----------------------------
@router.get("/conversations")
async def get_conversations(
    current_user: UserModel = Depends(get_current_user),
    chat_manager: ChatManager = Depends(get_chat_manager)
):
    conversations = chat_manager.get_conversations(current_user.id)

    return APIResponse(
        success=True,
        message="Conversations retrieved",
        data=[
            {
                "id": conv.id,
                "title": conv.title,
                "type": conv.conversation_type,
                "message_count": conv.message_count,
                "updated_at": conv.updated_at.isoformat()
            }
            for conv in conversations
        ]
    )


# -----------------------------
# Create Conversation
# -----------------------------
@router.post("/conversations")
async def create_conversation(
    req: ConversationCreate,
    current_user: UserModel = Depends(get_current_user),
    chat_manager: ChatManager = Depends(get_chat_manager)
):
    conversation = await chat_manager.create_conversation(
        user=current_user,
        title=req.title,
        conversation_type=req.conversation_type
    )

    return APIResponse(
        success=True,
        message="Conversation created",
        data={
            "id": conversation.id,
            "title": conversation.title,
            "type": conversation.conversation_type
        }
    )


# -----------------------------
# Get Messages
# -----------------------------
@router.get("/{conversation_id}/messages")
async def get_messages(
    conversation_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db),
    chat_manager: ChatManager = Depends(get_chat_manager)
):
    conversation = db.query(ConversationModel).filter(
        ConversationModel.id == conversation_id,
        ConversationModel.user_id == current_user.id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )

    messages = chat_manager.get_conversation_messages(conversation_id)

    return APIResponse(
        success=True,
        message="Messages retrieved",
        data=[
            {
                "id": msg.id,
                "role": msg.role,
                "content": msg.content,
                "created_at": msg.created_at.isoformat()
            }
            for msg in messages
        ]
    )


# -----------------------------
# Send Message (MAIN AI CALL)
# -----------------------------
@router.post("/{conversation_id}/message")
async def send_message(
    conversation_id: str,
    message_req: MessageCreate,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db),
    chat_manager: ChatManager = Depends(get_chat_manager)
):

    conversation = db.query(ConversationModel).filter(
        ConversationModel.id == conversation_id,
        ConversationModel.user_id == current_user.id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )

    try:
        result = await chat_manager.process_message(
            user=current_user,
            conversation=conversation,
            user_message=message_req.content,
            use_rag=True
        )

        return ChatResponse(
            success=True,
            message="Message processed",
            response=result["response"],
            tokens_used=result["tokens_used"],
            timestamp=datetime.utcnow()
        )

    except Exception as e:
        logger.error(f"Chat error: {str(e)}")

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="AI processing failed"
        )


# -----------------------------
# Delete Conversation
# -----------------------------
@router.delete("/{conversation_id}")
async def delete_conversation(
    conversation_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db),
    chat_manager: ChatManager = Depends(get_chat_manager)
):

    conversation = db.query(ConversationModel).filter(
        ConversationModel.id == conversation_id,
        ConversationModel.user_id == current_user.id
    ).first()

    if not conversation:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Conversation not found"
        )

    chat_manager.delete_conversation(conversation_id)

    return APIResponse(
        success=True,
        message="Conversation deleted"
    )

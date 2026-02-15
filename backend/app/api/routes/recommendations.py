from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import UserModel
from app.core.dependencies import get_current_user
from app.schemas.common import APIResponse
from app.services.ml.personalization import get_personalization_engine
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/suggestions")
async def get_learning_suggestions(
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get personalized learning recommendations."""
    try:
        engine = get_personalization_engine(db)
        recommendations = await engine.generate_recommendations(
            user_id=current_user.id,
            top_k=5
        )
        
        return APIResponse(
            success=True,
            message="Recommendations retrieved",
            data=[
                {
                    "id": rec.id,
                    "item_id": rec.recommended_item_id,
                    "type": rec.item_type,
                    "reason": rec.recommendation_reason,
                    "confidence": rec.confidence_score
                }
                for rec in recommendations
            ]
        )
    except Exception as e:
        logger.error(f"Error getting recommendations: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

@router.get("/behavior-analysis")
async def analyze_user_behavior(
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Analyze user behavior and learning patterns."""
    try:
        engine = get_personalization_engine(db)
        analysis = await engine.analyze_user_behavior(current_user.id)
        
        return APIResponse(
            success=True,
            message="Behavior analysis complete",
            data=analysis
        )
    except Exception as e:
        logger.error(f"Error analyzing behavior: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

@router.post("/track-completion")
async def track_completion(
    course_id: str,
    topic: str,
    time_spent: int,
    quiz_score: float = None,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Track lesson completion."""
    from app.services.analytics.tracker import get_analytics_tracker
    
    try:
        tracker = get_analytics_tracker(db)
        tracker.track_lesson_completion(
            user_id=current_user.id,
            course_id=course_id,
            topic=topic,
            time_spent=time_spent,
            quiz_score=quiz_score
        )
        
        return APIResponse(
            success=True,
            message="Completion tracked"
        )
    except Exception as e:
        logger.error(f"Error tracking completion: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

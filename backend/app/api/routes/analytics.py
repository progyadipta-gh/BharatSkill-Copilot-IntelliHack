from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import UserModel
from app.core.dependencies import get_current_user
from app.schemas.common import APIResponse
from app.services.analytics.tracker import get_analytics_tracker
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/user/summary")
async def get_user_analytics_summary(
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get user's learning analytics summary."""
    try:
        tracker = get_analytics_tracker(db)
        analytics = tracker.get_user_analytics(current_user.id)
        
        return APIResponse(
            success=True,
            message="Analytics retrieved",
            data=analytics
        )
    except Exception as e:
        logger.error(f"Error getting user analytics: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

@router.get("/cohort")
async def get_cohort_analytics(
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Get cohort-level analytics (all users)."""
    try:
        tracker = get_analytics_tracker(db)
        analytics = tracker.get_cohort_analytics()
        
        return APIResponse(
            success=True,
            message="Cohort analytics retrieved",
            data=analytics
        )
    except Exception as e:
        logger.error(f"Error getting cohort analytics: {str(e)}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR)

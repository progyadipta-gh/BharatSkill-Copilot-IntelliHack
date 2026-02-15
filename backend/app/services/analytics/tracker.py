from sqlalchemy.orm import Session
from app.models.profile import UserProgressModel
from typing import Dict, List
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class AnalyticsTracker:
    def __init__(self, db: Session):
        self.db = db
    
    def track_lesson_completion(
        self,
        user_id: str,
        course_id: str,
        topic: str,
        time_spent: int,
        quiz_score: float = None
    ):
        """Track lesson completion and update progress."""
        try:
            progress = self.db.query(UserProgressModel).filter(
                UserProgressModel.user_id == user_id,
                UserProgressModel.course_id == course_id,
                UserProgressModel.topic == topic
            ).first()
            
            if not progress:
                progress = UserProgressModel(
                    id=f"{user_id}_{course_id}_{topic}",
                    user_id=user_id,
                    course_id=course_id,
                    topic=topic,
                    completed_lessons=1,
                    total_lessons=1
                )
                self.db.add(progress)
            else:
                progress.completed_lessons += 1
            
            progress.time_spent += time_spent
            progress.quiz_score = quiz_score
            progress.last_accessed = datetime.utcnow()
            
            if progress.total_lessons > 0:
                progress.completion_percentage = (
                    progress.completed_lessons / progress.total_lessons * 100
                )
            
            self.db.commit()
            logger.info(f"Tracked lesson completion for user {user_id}")
        except Exception as e:
            logger.error(f"Error tracking lesson completion: {str(e)}")
    
    def get_user_analytics(self, user_id: str) -> Dict:
        """Get comprehensive analytics for a user."""
        try:
            progress_records = self.db.query(UserProgressModel).filter(
                UserProgressModel.user_id == user_id
            ).all()
            
            if not progress_records:
                return {
                    "total_time": 0,
                    "courses_in_progress": 0,
                    "completion_rate": 0,
                    "average_score": 0
                }
            
            total_time = sum(p.time_spent for p in progress_records)
            completion_rate = sum(p.completion_percentage for p in progress_records) / len(progress_records)
            
            scores = [p.quiz_score for p in progress_records if p.quiz_score is not None]
            average_score = sum(scores) / len(scores) if scores else 0
            
            return {
                "total_time": total_time,
                "courses_in_progress": len(progress_records),
                "completion_rate": completion_rate,
                "average_score": average_score,
                "last_activity": max(
                    (p.last_accessed for p in progress_records if p.last_accessed),
                    default=None
                ).isoformat() if any(p.last_accessed for p in progress_records) else None
            }
        except Exception as e:
            logger.error(f"Error getting user analytics: {str(e)}")
            return {}
    
    def get_cohort_analytics(self) -> Dict:
        """Get analytics for all users (cohort)."""
        try:
            progress_records = self.db.query(UserProgressModel).all()
            
            if not progress_records:
                return {}
            
            user_ids = set(p.user_id for p in progress_records)
            
            return {
                "total_users": len(user_ids),
                "total_courses": len(set(p.course_id for p in progress_records)),
                "average_completion_rate": sum(
                    p.completion_percentage for p in progress_records
                ) / len(progress_records),
                "total_learning_hours": sum(
                    p.time_spent for p in progress_records
                ) // 60
            }
        except Exception as e:
            logger.error(f"Error getting cohort analytics: {str(e)}")
            return {}

def get_analytics_tracker(db: Session) -> AnalyticsTracker:
    return AnalyticsTracker(db)

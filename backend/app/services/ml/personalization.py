from typing import List, Dict, Optional
from sqlalchemy.orm import Session
from app.models.profile import UserProfileModel, UserProgressModel, RecommendationModel
from app.models.user import UserModel
from app.models.document import DocumentModel
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class PersonalizationEngine:
    def __init__(self, db: Session):
        self.db = db
    
    async def analyze_user_behavior(self, user_id: str) -> Dict:
        """Analyze user behavior to build profile."""
        try:
            # Get user progress data
            progress_records = self.db.query(UserProgressModel).filter(
                UserProgressModel.user_id == user_id
            ).all()
            
            if not progress_records:
                return {
                    "skill_level": "beginner",
                    "learning_rate": 0,
                    "completion_rate": 0
                }
            
            # Calculate metrics
            total_completed = sum(p.completed_lessons for p in progress_records)
            total_available = sum(p.total_lessons for p in progress_records)
            avg_quiz_score = np.mean([p.quiz_score for p in progress_records if p.quiz_score])
            
            # Determine skill level
            if avg_quiz_score and avg_quiz_score >= 80:
                skill_level = "advanced"
            elif avg_quiz_score and avg_quiz_score >= 60:
                skill_level = "intermediate"
            else:
                skill_level = "beginner"
            
            completion_rate = (total_completed / total_available * 100) if total_available > 0 else 0
            
            # Identify strong and weak areas
            strong_areas = [p.topic for p in progress_records if p.completion_percentage >= 80]
            weak_areas = [p.topic for p in progress_records if p.completion_percentage < 50]
            
            return {
                "skill_level": skill_level,
                "completion_rate": completion_rate,
                "strong_areas": strong_areas,
                "weak_areas": weak_areas,
                "avg_quiz_score": float(avg_quiz_score) if avg_quiz_score else 0,
                "total_learning_time": sum(p.time_spent for p in progress_records)
            }
        except Exception as e:
            logger.error(f"Error analyzing user behavior: {str(e)}")
            return {}
    
    async def generate_recommendations(
        self,
        user_id: str,
        top_k: int = 5
    ) -> List[RecommendationModel]:
        """Generate personalized learning recommendations."""
        try:
            # Get user profile
            profile = self.db.query(UserProfileModel).filter(
                UserProfileModel.user_id == user_id
            ).first()
            
            if not profile:
                return []
            
            # Get user progress
            progress = self.db.query(UserProgressModel).filter(
                UserProgressModel.user_id == user_id
            ).all()
            
            completed_topics = set(p.topic for p in progress if p.completion_percentage >= 80)
            weak_topics = set(p.topic for p in progress if p.completion_percentage < 50)
            
            # Get available documents
            documents = self.db.query(DocumentModel).all()
            
            recommendations = []
            
            # Recommend based on weak areas
            for doc in documents:
                if doc.topic in weak_topics:
                    recommendation = RecommendationModel(
                        id=str(uuid.uuid4()),
                        user_id=user_id,
                        recommended_item_id=doc.id,
                        item_type="document",
                        recommendation_reason=f"Strengthen your knowledge in {doc.topic}",
                        confidence_score=0.85
                    )
                    recommendations.append(recommendation)
            
            # Recommend based on interests
            if profile.interests:
                for doc in documents:
                    if doc.topic in profile.interests and doc.topic not in completed_topics:
                        recommendation = RecommendationModel(
                            id=str(uuid.uuid4()),
                            user_id=user_id,
                            recommended_item_id=doc.id,
                            item_type="document",
                            recommendation_reason=f"Explore {doc.topic} - matches your interests",
                            confidence_score=0.75
                        )
                        recommendations.append(recommendation)
            
            # Sort by confidence and return top-k
            recommendations.sort(key=lambda x: x.confidence_score, reverse=True)
            
            # Save to database
            for rec in recommendations[:top_k]:
                self.db.add(rec)
            self.db.commit()
            
            return recommendations[:top_k]
        except Exception as e:
            logger.error(f"Error generating recommendations: {str(e)}")
            return []
    
    def calculate_user_similarity(
        self,
        user_id: str,
        top_k: int = 5
    ) -> List[tuple]:
        """Find similar users for collaborative filtering."""
        try:
            # Get user progress
            user_progress = self.db.query(UserProgressModel).filter(
                UserProgressModel.user_id == user_id
            ).all()
            
            if not user_progress:
                return []
            
            # Create user vector based on progress
            user_topics = [p.topic for p in user_progress]
            user_vector = np.array([p.completion_percentage for p in user_progress])
            
            # Get all other users' progress
            all_users = self.db.query(UserProgressModel.user_id).distinct().all()
            
            similarities = []
            for other_user_tuple in all_users:
                other_user_id = other_user_tuple[0]
                if other_user_id == user_id:
                    continue
                
                other_progress = self.db.query(UserProgressModel).filter(
                    UserProgressModel.user_id == other_user_id
                ).all()
                
                if not other_progress:
                    continue
                
                other_vector = np.array([p.completion_percentage for p in other_progress])
                
                # Calculate cosine similarity
                if len(user_vector) == len(other_vector):
                    similarity = cosine_similarity([user_vector], [other_vector])[0][0]
                    similarities.append((other_user_id, similarity))
            
            similarities.sort(key=lambda x: x[1], reverse=True)
            return similarities[:top_k]
        except Exception as e:
            logger.error(f"Error calculating user similarity: {str(e)}")
            return []
    
    def predict_completion_time(
        self,
        user_id: str,
        topic: str
    ) -> int:
        """Predict how long it will take user to complete a topic."""
        try:
            # Get similar users' data
            similar_users = self.calculate_user_similarity(user_id, top_k=5)
            
            if not similar_users:
                return 60  # Default 60 minutes
            
            # Get completion times for similar users on this topic
            completion_times = []
            for similar_user_id, _ in similar_users:
                progress = self.db.query(UserProgressModel).filter(
                    UserProgressModel.user_id == similar_user_id,
                    UserProgressModel.topic == topic
                ).first()
                
                if progress:
                    completion_times.append(progress.time_spent)
            
            if not completion_times:
                return 60
            
            # Return average completion time
            return int(np.mean(completion_times))
        except Exception as e:
            logger.error(f"Error predicting completion time: {str(e)}")
            return 60

def get_personalization_engine(db: Session) -> PersonalizationEngine:
    return PersonalizationEngine(db)

from sqlalchemy import Column, String, DateTime, Float, Integer, JSON, ForeignKey
from app.database import Base

from datetime import datetime



class UserProfileModel(Base):
    __tablename__ = "user_profiles"
    
    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), ForeignKey("users.id"), unique=True)
    skill_level = Column(String(50))  # beginner, intermediate, advanced
    learning_style = Column(String(50))  # visual, auditory, reading, kinesthetic
    interests = Column(JSON)  # List of interests
    learning_goals = Column(JSON)  # List of goals
    preferred_difficulty = Column(String(50))  # easy, medium, hard
    study_frequency = Column(String(50))  # daily, weekly, occasional
    total_learning_time = Column(Integer, default=0)  # in minutes
    profile_completeness = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<UserProfile {self.user_id}>"

class UserProgressModel(Base):
    __tablename__ = "user_progress"
    
    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), ForeignKey("users.id"))
    course_id = Column(String(36))
    topic = Column(String(255))
    completed_lessons = Column(Integer, default=0)
    total_lessons = Column(Integer, default=0)
    completion_percentage = Column(Float, default=0.0)
    quiz_score = Column(Float)  # Latest quiz score
    time_spent = Column(Integer, default=0)  # in minutes
    strength_areas = Column(JSON)  # Topics user is strong in
    weak_areas = Column(JSON)  # Topics user needs improvement
    last_accessed = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<UserProgress {self.user_id}>"

class RecommendationModel(Base):
    __tablename__ = "recommendations"
    
    id = Column(String(36), primary_key=True)
    user_id = Column(String(36), ForeignKey("users.id"))
    recommended_item_id = Column(String(36))
    item_type = Column(String(50))  # course, lesson, topic
    recommendation_reason = Column(String(255))
    confidence_score = Column(Float)  # 0-1
    is_clicked = Column(String(10), default="false")
    is_completed = Column(String(10), default="false")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Recommendation {self.id}>"

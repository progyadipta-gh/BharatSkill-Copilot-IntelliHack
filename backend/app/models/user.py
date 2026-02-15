from sqlalchemy import Column, String, DateTime, Boolean, Enum as SQLEnum
from app.database import Base

from datetime import datetime
import enum



class LanguageEnum(str, enum.Enum):
    EN = "en"
    HI = "hi"

class UserModel(Base):
    __tablename__ = "users"
    
    id = Column(String(36), primary_key=True)
    email = Column(String(255), unique=True, index=True)
    name = Column(String(255))
    hashed_password = Column(String(255))
    language = Column(SQLEnum(LanguageEnum), default=LanguageEnum.EN)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<User {self.email}>"

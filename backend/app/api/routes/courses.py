from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import UserModel
from app.core.dependencies import get_current_user
from app.schemas.common import APIResponse

router = APIRouter()

@router.get("/")
async def list_courses(
    current_user: UserModel = Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100)
):
    # Placeholder - will implement with database
    return APIResponse(
        success=True,
        message="Courses retrieved",
        data=[]
    )

@router.get("/{course_id}")
async def get_course(
    course_id: str,
    current_user: UserModel = Depends(get_current_user)
):
    return APIResponse(
        success=True,
        message="Course retrieved",
        data=None
    )

@router.post("/{course_id}/progress")
async def update_course_progress(
    course_id: str,
    current_user: UserModel = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return APIResponse(
        success=True,
        message="Progress updated"
    )

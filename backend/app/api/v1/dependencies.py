from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.security import get_current_user
from app.models.job import User

def get_current_active_user(db: Session = Depends(get_db)):
    user = get_current_user(db)
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return user
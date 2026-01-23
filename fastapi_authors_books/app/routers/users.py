# app/routers/users.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db
from app.tasks import send_email_task  # Celery task

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

@router.post("/signup", response_model=schemas.UserOut)
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    db_user = models.User(
        email=user.email,
        password=user.password,  # TODO: hash password in real app
        full_name=user.full_name,
        is_verified=False
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    try:
        send_email_task.apply_async(
            args=[db_user.email, "Complete Your Signup",
                  f"Hi {db_user.full_name or 'there'}, please complete your signup."],
            countdown=7*24*3600  # 7 days in seconds
        )
        print(f"Email task queued successfully for {db_user.email}")
    except Exception as e:
        print(f"Failed to queue email task for {db_user.email}: {e}")

    return db_user

from fastapi import APIRouter, Depends, HTTPException, dependencies
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from ..auth import (
    create_access_token,
    hash_password,
    verify_password,
    verify_protected_route,
)
from ..db import get_db
from ..models.user import User as UserModel
from ..schemas.user import Token, UserCreate

router = APIRouter(prefix="/auth", tags=["users"])


@router.post("/register", dependencies=[Depends(verify_protected_route)])
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    try:
        new_user = UserModel(**user.model_dump())
        new_user.password = hash_password(new_user.password)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Username already exists")
    return "Created user successfully"


@router.post("/login", response_model=Token)
def login_user(user: UserCreate, db: Session = Depends(get_db)) -> dict[str, str]:
    existing_user = db.scalars(
        select(UserModel).where(UserModel.username == user.username)
    ).first()
    if not existing_user or not verify_password(user.password, existing_user.password):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    return {
        "access_token": create_access_token({"user": existing_user.username}),
        "token_type": "bearer",
    }

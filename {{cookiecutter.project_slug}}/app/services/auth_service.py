from sqlalchemy.orm import Session
from app.db.models.user import User
from app.core.security import get_password_hash, verify_password, create_token_pair
from app.schemas.user import UserCreate, UserRead
from typing import Optional, Tuple


def get_user_by_email(db: Session, email: str) -> Optional[User]:
    return db.query(User).filter(User.email == email.lower()).first()


def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user_create: UserCreate) -> User:
    # Check if user already exists
    existing_user = get_user_by_email(db, user_create.email)
    if existing_user:
        raise ValueError("Email already registered")
    
    hashed_password = get_password_hash(user_create.password)
    user = User(
        email=user_create.email.lower(),
        hashed_password=hashed_password,
        is_active=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    if not user.is_active:
        return None
    return user


def create_tokens_for_user(user: User) -> Tuple[str, str]:
    """Create both access and refresh tokens for a user"""
    return create_token_pair(user.id, user.email)


def verify_refresh_token(db: Session, refresh_token: str) -> Optional[User]:
    """Verify refresh token and return user if valid"""
    from app.core.security import verify_token
    
    payload = verify_token(refresh_token)
    if not payload or payload.get("type") != "refresh":
        return None
    
    user_id = payload.get("sub")
    if not user_id:
        return None
    
    user = get_user_by_id(db, int(user_id))
    if not user or not user.is_active:
        return None
    
    return user
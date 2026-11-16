from sqlalchemy.orm import Session

from app.models import User
from app.schemas import UserCreate
from app.utils.security import hash_password


from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import IntegrityError

from app.models import User, Role
from app.schemas import UserCreate, UserUpdate
from app.utils.security import hash_password


def create_user(db: Session, user_data: UserCreate):

    existing_user = db.query(User).filter(
        (User.username == user_data.username) |
        (User.email == user_data.email)
    ).first()

    if existing_user:
        if existing_user.username == user_data.username:
            raise ValueError("Username already exists")

        raise ValueError("Email already exists")

    db_user = User(
        username=user_data.username,
        email=user_data.email,
        password_hash=hash_password(user_data.password),
        full_name=user_data.full_name,
        phone=user_data.phone
    )

    try:
        db.add(db_user)
        db.commit()
        db.refresh(db_user)

    except IntegrityError:
        db.rollback()
        raise ValueError("Username or email already exists")

    except Exception:
        db.rollback()
        raise

    return db_user


def get_all_users(db: Session):
    return (
        db.query(User)
        .options(joinedload(User.role))
        .order_by(User.id.desc())
        .all()
    )


def get_user_by_id(db: Session, user_id: int):
    return (
        db.query(User)
        .options(joinedload(User.role))
        .filter(User.id == user_id)
        .first()
    )


def update_user(
    db: Session,
    user_id: int,
    user_data: UserUpdate
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise ValueError("User not found")

    update_data = user_data.model_dump(exclude_unset=True)

    if "username" in update_data:
        existing = db.query(User).filter(
            User.username == update_data["username"],
            User.id != user_id
        ).first()

        if existing:
            raise ValueError("Username already exists")

    if "email" in update_data:
        existing = db.query(User).filter(
            User.email == update_data["email"],
            User.id != user_id
        ).first()

        if existing:
            raise ValueError("Email already exists")

    for key, value in update_data.items():
        setattr(user, key, value)

    try:
        db.commit()
        db.refresh(user)

    except IntegrityError:
        db.rollback()
        raise ValueError("Username or email already exists")

    except Exception:
        db.rollback()
        raise

    return user


def update_user_status(
    db: Session,
    user_id: int,
    is_active: bool
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise ValueError("User not found")

    user.is_active = is_active

    try:
        db.commit()
        db.refresh(user)

    except Exception:
        db.rollback()
        raise

    return user


def assign_role_to_user(
    db: Session,
    user_id: int,
    role_id: int
):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise ValueError("User not found")

    role = db.query(Role).filter(
        Role.id == role_id
    ).first()

    if not role:
        raise ValueError("Role not found")

    user.role_id = role.id

    try:
        db.commit()
        db.refresh(user)

    except Exception:
        db.rollback()
        raise

    return user


def remove_user_role(db: Session, user_id: int):
    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if not user:
        raise ValueError("User not found")

    user.role_id = None

    try:
        db.commit()
        db.refresh(user)

    except Exception:
        db.rollback()
        raise

    return user

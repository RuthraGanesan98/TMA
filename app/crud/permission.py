
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models import Permission
from app.schemas import PermissionCreate, PermissionUpdate


def create_permission(db: Session, permission_data: PermissionCreate):

    existing_permission = db.query(Permission).filter(
        Permission.name == permission_data.name
    ).first()

    if existing_permission:
        raise ValueError("Permission already exists")

    db_permission = Permission(
        name=permission_data.name,
        description=permission_data.description
    )

    try:
        db.add(db_permission)
        db.commit()
        db.refresh(db_permission)

    except IntegrityError:
        db.rollback()
        raise ValueError("Permission name already exists")

    except Exception:
        db.rollback()
        raise

    return db_permission


def get_all_permissions(db: Session):
    return db.query(Permission).order_by(
        Permission.id.desc()
    ).all()


def get_permission_by_id(db: Session, permission_id: int):
    return db.query(Permission).filter(
        Permission.id == permission_id
    ).first()


def update_permission(
    db: Session,
    permission_id: int,
    permission_data: PermissionUpdate
):
    permission = get_permission_by_id(db, permission_id)

    if not permission:
        raise ValueError("Permission not found")

    update_data = permission_data.model_dump(exclude_unset=True)

    if "name" in update_data:
        existing_permission = db.query(Permission).filter(
            Permission.name == update_data["name"],
            Permission.id != permission_id
        ).first()

        if existing_permission:
            raise ValueError("Permission name already exists")

    for key, value in update_data.items():
        setattr(permission, key, value)

    try:
        db.commit()
        db.refresh(permission)

    except IntegrityError:
        db.rollback()
        raise ValueError("Permission name already exists")

    except Exception:
        db.rollback()
        raise

    return permission


def delete_permission(db: Session, permission_id: int):

    permission = get_permission_by_id(db, permission_id)

    if not permission:
        raise ValueError("Permission not found")

    try:
        db.delete(permission)
        db.commit()

    except Exception:
        db.rollback()
        raise

    return permission

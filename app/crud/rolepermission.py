
from sqlalchemy.orm import Session, selectinload

from app.models import Role, Permission


def assign_permissions_to_role(
    db: Session,
    role_id: int,
    permission_ids: list[int]
):
    role = (
        db.query(Role)
        .options(selectinload(Role.permissions))
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        raise ValueError("Role not found")

    # Remove duplicate IDs
    permission_ids = list(set(permission_ids))

    permissions = db.query(Permission).filter(
        Permission.id.in_(permission_ids)
    ).all()

    # Validate all permission IDs
    if len(permissions) != len(permission_ids):
        raise ValueError("One or more permissions not found")

    try:
        # Avoid assigning duplicate permissions
        existing_ids = {
            permission.id for permission in role.permissions
        }

        for permission in permissions:
            if permission.id not in existing_ids:
                role.permissions.append(permission)

        db.commit()
        db.refresh(role)

    except Exception:
        db.rollback()
        raise

    return role


def get_role_permissions(db: Session, role_id: int):

    role = (
        db.query(Role)
        .options(selectinload(Role.permissions))
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        raise ValueError("Role not found")

    return role


def remove_permission_from_role(
    db: Session,
    role_id: int,
    permission_id: int
):
    role = (
        db.query(Role)
        .options(selectinload(Role.permissions))
        .filter(Role.id == role_id)
        .first()
    )

    if not role:
        raise ValueError("Role not found")

    permission = next(
        (
            item for item in role.permissions
            if item.id == permission_id
        ),
        None
    )

    if not permission:
        raise ValueError("Permission is not assigned to this role")

    try:
        role.permissions.remove(permission)
        db.commit()

    except Exception:
        db.rollback()
        raise

    return True

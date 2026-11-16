
from sqlalchemy.orm import Session, selectinload


from app.models import Role, Permission
from app.schemas import RoleCreate, RoleUpdate


# Create Role

def create_role(db: Session, role: RoleCreate):

    db_role = Role(
        name=role.name,
        description=role.description
    )

    db.add(db_role)
    db.commit()
    db.refresh(db_role)

    return db_role


# Get All Roles

def get_roles(db: Session):

    return db.query(Role).all()


# Get Role By ID

def get_role(db: Session, role_id: int):

    return db.query(Role).filter(
        Role.id == role_id
    ).first()


# Update Role

def update_role(
    db: Session,
    role_id: int,
    role: RoleUpdate
):

    db_role = get_role(db, role_id)

    if not db_role:
        return None

    update_data = role.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_role, key, value)

    db.commit()
    db.refresh(db_role)

    return db_role


# Delete Role

def delete_role(db: Session, role_id: int):

    db_role = get_role(db, role_id)

    if not db_role:
        return None

    db.delete(db_role)
    db.commit()

    return db_role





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

    permission_ids = list(set(permission_ids))

    permissions = db.query(Permission).filter(
        Permission.id.in_(permission_ids)
    ).all()

    if len(permissions) != len(permission_ids):
        raise ValueError("One or more permissions not found")

    try:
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

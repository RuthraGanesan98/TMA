
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    RolePermissionAssign,
    RolePermissionResponse
)

from app.crud.role import (
    assign_permissions_to_role,
    get_role_permissions,
    remove_permission_from_role
)
from app.crud.permission import (
    PermissionCreate, 
    create_permission,
    delete_permission, 
    update_permission                             
)

router =APIRouter(
    prefix="/rolepermission",
    tags=["RolePermission"]
)


@router.post(
    "/{role_id}/permissions",
    response_model=RolePermissionResponse
)


def assign_role_permissions(
    role_id: int,
    permission_data: RolePermissionAssign,
    db: Session = Depends(get_db)
):
    try:
        role = assign_permissions_to_role(
            db,
            role_id,
            permission_data.permission_ids
        )

        return {
            "role_id": role.id,
            "permissions": role.permissions
        }

    except ValueError as e:
        message = str(e)

        error_status = (
            status.HTTP_404_NOT_FOUND
            if message == "Role not found"
            else status.HTTP_400_BAD_REQUEST
        )

        raise HTTPException(
            status_code=error_status,
            detail=message
        )


@router.get(
    "/{role_id}/permissions",
    response_model=RolePermissionResponse
)
def get_permissions_for_role(
    role_id: int,
    db: Session = Depends(get_db)
):
    try:
        role = get_role_permissions(db, role_id)

        return {
            "role_id": role.id,
            "permissions": role.permissions
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.delete(
    "/{role_id}/permissions/{permission_id}"
)
def remove_role_permission(
    role_id: int,
    permission_id: int,
    db: Session = Depends(get_db)
):
    try:
        remove_permission_from_role(
            db,
            role_id,
            permission_id
        )

        return {
            "message": "Permission removed from role successfully"
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

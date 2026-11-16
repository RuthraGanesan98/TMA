
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import PermissionCreate, PermissionUpdate, PermissionResponse

from app.crud.permission import (
    create_permission,
    get_all_permissions,
    get_permission_by_id,
    update_permission,
    delete_permission
)


router = APIRouter(
    prefix="/permissions",
    tags=["Permissions"]
)


@router.post(
    "/",
    response_model=PermissionResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_permission(
    permission_data: PermissionCreate,
    db: Session = Depends(get_db)
):
    try:
        return create_permission(db, permission_data)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


@router.get(
    "/",
    response_model=list[PermissionResponse]
)
def get_permissions(db: Session = Depends(get_db)):
    return get_all_permissions(db)


@router.get(
    "/{permission_id}",
    response_model=PermissionResponse
)
def get_permission(
    permission_id: int,
    db: Session = Depends(get_db)
):
    permission = get_permission_by_id(db, permission_id)

    if not permission:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Permission not found"
        )

    return permission


@router.patch(
    "/{permission_id}",
    response_model=PermissionResponse
)
def edit_permission(
    permission_id: int,
    permission_data: PermissionUpdate,
    db: Session = Depends(get_db)
):
    try:
        return update_permission(
            db,
            permission_id,
            permission_data
        )

    except ValueError as e:
        message = str(e)

        error_status = (
            status.HTTP_404_NOT_FOUND
            if message == "Permission not found"
            else status.HTTP_409_CONFLICT
        )

        raise HTTPException(
            status_code=error_status,
            detail=message
        )


@router.delete(
    "/{permission_id}",
    status_code=status.HTTP_200_OK
)
def remove_permission(
    permission_id: int,
    db: Session = Depends(get_db)
):
    try:
        delete_permission(db, permission_id)

        return {
            "message": "Permission deleted successfully",
            "permission_id": permission_id
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )

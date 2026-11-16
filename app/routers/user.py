
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas import (
    UserCreate,
    UserUpdate,
    UserResponse,
    UserWithRoleResponse,
    UserRoleAssign,
    UserStatusResponse
)

from app.crud.user import (
    create_user,
    get_all_users,
    get_user_by_id,
    update_user,
    update_user_status,
    assign_role_to_user,
    remove_user_role
)


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# Create User
@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED
)
def create_new_user(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    try:
        return create_user(db, user_data)

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


# Get All Users
@router.get(
    "/",
    response_model=list[UserResponse]
)
def get_users(db: Session = Depends(get_db)):
    return get_all_users(db)


# Get User By ID
@router.get(
    "/{user_id}",
    response_model=UserWithRoleResponse
)
def get_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = get_user_by_id(db, user_id)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


# Update User
@router.patch(
    "/{user_id}",
    response_model=UserResponse
)
def edit_user(
    user_id: int,
    user_data: UserUpdate,
    db: Session = Depends(get_db)
):
    try:
        return update_user(db, user_id, user_data)

    except ValueError as e:
        message = str(e)

        error_status = (
            status.HTTP_404_NOT_FOUND
            if message == "User not found"
            else status.HTTP_409_CONFLICT
        )

        raise HTTPException(
            status_code=error_status,
            detail=message
        )


# Activate User
@router.patch(
    "/{user_id}/activate",
    response_model=UserStatusResponse
)
def activate_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    try:
        user = update_user_status(db, user_id, True)

        return {
            "id": user.id,
            "username": user.username,
            "is_active": user.is_active,
            "message": "User activated successfully"
        }

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


# Deactivate User
@router.patch(
    "/{user_id}/deactivate",
    response_model=UserStatusResponse
)
def deactivate_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    try:
        user = update_user_status(db, user_id, False)

        return {
            "id": user.id,
            "username": user.username,
            "is_active": user.is_active,
            "message": "User deactivated successfully"
        }

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


# Assign Role to User
@router.patch(
    "/{user_id}/role",
    response_model=UserWithRoleResponse
)
def assign_user_role(
    user_id: int,
    role_data: UserRoleAssign,
    db: Session = Depends(get_db)
):
    try:
        return assign_role_to_user(
            db,
            user_id,
            role_data.role_id
        )

    except ValueError as e:
        message = str(e)

        error_status = (
            404 if message in ["User not found", "Role not found"]
            else 400
        )

        raise HTTPException(
            status_code=error_status,
            detail=message
        )


# Remove Role from User
@router.delete(
    "/{user_id}/role",
    response_model=UserResponse
)
def remove_role(
    user_id: int,
    db: Session = Depends(get_db)
):
    try:
        return remove_user_role(db, user_id)

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )

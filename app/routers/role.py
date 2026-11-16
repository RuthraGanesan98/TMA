
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import RoleCreate, RoleUpdate, RoleResponse
from app.crud import role as role_crud


router = APIRouter(
    prefix="/roles",
    tags=["Roles"]
)


# Create Role
@router.post(
    "/",
    response_model=RoleResponse,
    status_code=status.HTTP_201_CREATED
)
def create_role(
    role: RoleCreate,
    db: Session = Depends(get_db)
):
    try:
        return role_crud.create_role(db, role)
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Unable to create role. Check whether the role name already exists."
        )


# Get All Roles

@router.get(
    "/",
    response_model=list[RoleResponse]
)
def get_roles(db: Session = Depends(get_db)):

    return role_crud.get_roles(db)


# Get Role By ID

@router.get(
    "/{role_id}",
    response_model=RoleResponse
)
def get_role(
    role_id: int,
    db: Session = Depends(get_db)
):

    db_role = role_crud.get_role(db, role_id)

    if db_role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    return db_role


# Update Role

@router.put(
    "/{role_id}",
    response_model=RoleResponse
)
def update_role(
    role_id: int,
    role: RoleUpdate,
    db: Session = Depends(get_db)
):

    db_role = role_crud.update_role(db, role_id, role)

    if db_role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    return db_role


# Delete Role

@router.delete(
    "/{role_id}"
)
def delete_role(
    role_id: int,
    db: Session = Depends(get_db)
):

    db_role = role_crud.delete_role(db, role_id)

    if db_role is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Role not found"
        )

    return {
        "message": "Role deleted successfully",
        "role_id": role_id
    }

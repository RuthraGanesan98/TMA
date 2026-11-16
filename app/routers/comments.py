
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas import (
    CommentCreate,
    CommentUpdate,
    CommentResponse
)
from app.crud.comments import create_comment, get_comment, get_comments, get_comments_by_task, update_comment, delete_comment


router = APIRouter(
    prefix="/comments",
    tags=["Comments"]
)


# Create Comment

@router.post(
    "/",
    response_model=CommentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_comment_request(
    task_id: int,
    created_by: int,
    comment: CommentCreate,
    db: Session = Depends(get_db)
):
    db_comment = create_comment(
        db, comment, task_id, created_by
    )

    if db_comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return db_comment


# Get All Comments

@router.get(
    "/",
    response_model=list[CommentResponse]
)
def get_comments_req(db: Session = Depends(get_db)):

    return get_comments(db)


# Get Comments By Task ID

@router.get(
    "/task/{task_id}",
    response_model=list[CommentResponse]
)
def get_comments_by_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    return get_comments_by_task(db, task_id)


# Get Comment By ID

@router.get(
    "/{comment_id}",
    response_model=CommentResponse
)
def get_comment(
    comment_id: int,
    db: Session = Depends(get_db)
):

    db_comment = get_comment(db, comment_id)

    if db_comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
        )

    return db_comment


# Update Comment

@router.put(
    "/{comment_id}",
    response_model=CommentResponse
)
def update_comment(
    comment_id: int,
    comment: CommentUpdate,
    db: Session = Depends(get_db)
):

    db_comment = update_comment(
        db, comment_id, comment
    )

    if db_comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
        )

    return db_comment


# Delete Comment

@router.delete("/{comment_id}")
def delete_comment(
    comment_id: int,
    db: Session = Depends(get_db)
):

    db_comment = delete_comment(db, comment_id)

    if db_comment is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Comment not found"
        )

    return {
        "message": "Comment deleted successfully",
        "comment_id": comment_id
    }


from sqlalchemy.orm import Session

from app.models import Comment, Task
from app.schemas import CommentCreate, CommentUpdate


# Create Comment

def create_comment(
    db: Session,
    comment: CommentCreate,
    task_id: int,
    created_by: int
):
    db_task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not db_task:
        return None

    db_comment = Comment(
        content=comment.content,
        task_id=task_id,
        created_by=created_by
    )

    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)

    return db_comment


# Get All Comments

def get_comments(db: Session):
    return db.query(Comment).all()


# Get Comments By Task ID

def get_comments_by_task(db: Session, task_id: int):
    return db.query(Comment).filter(
        Comment.task_id == task_id
    ).all()


# Get Comment By ID

def get_comment(db: Session, comment_id: int):
    return db.query(Comment).filter(
        Comment.id == comment_id
    ).first()


# Update Comment

def update_comment(
    db: Session,
    comment_id: int,
    comment: CommentUpdate
):
    db_comment = get_comment(db, comment_id)

    if not db_comment:
        return None

    db_comment.content = comment.content

    db.commit()
    db.refresh(db_comment)

    return db_comment


# Delete Comment

def delete_comment(db: Session, comment_id: int):
    db_comment = get_comment(db, comment_id)

    if not db_comment:
        return None

    db.delete(db_comment)
    db.commit()

    return db_comment

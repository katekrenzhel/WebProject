from sqlalchemy.orm import Session
import models, schemas
from auth import hash_password

# USERS
def create_user(db: Session, user: schemas.UserCreate):
    db_user = models.User(
        username=user.username,
        password=hash_password(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


# TASKS
def create_task(db: Session, task: schemas.TaskCreate, user_id: int):
    db_task = models.Task(**task.dict(), owner_id=user_id)
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_tasks(db: Session, skip=0, limit=10, title=None, sort=None):
    query = db.query(models.Task)

    if title:
        query = query.filter(models.Task.title.contains(title))

    if sort == "asc":
        query = query.order_by(models.Task.id.asc())
    elif sort == "desc":
        query = query.order_by(models.Task.id.desc())

    return query.offset(skip).limit(limit).all()

def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(models.Task.id == task_id).first()

def update_task(db: Session, task_id: int, task: schemas.TaskCreate):
    db_task = get_task(db, task_id)
    if not db_task:
        return None

    db_task.title = task.title
    db_task.description = task.description

    db.commit()
    db.refresh(db_task)
    return db_task

def delete_task(db: Session, task_id: int):
    db_task = get_task(db, task_id)
    if not db_task:
        return None

    db.delete(db_task)
    db.commit()
    return db_task


# COMMENTS
def create_comment(db: Session, comment: schemas.CommentCreate, task_id: int):
    db_comment = models.Comment(**comment.dict(), task_id=task_id)
    db.add(db_comment)
    db.commit()
    db.refresh(db_comment)
    return db_comment

def delete_comment(db: Session, comment_id: int):
    db_comment = db.query(models.Comment).filter(models.Comment.id == comment_id).first()
    if not db_comment:
        return None

    db.delete(db_comment)
    db.commit()
    return db_comment
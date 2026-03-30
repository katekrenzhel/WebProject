from fastapi import FastAPI, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, SessionLocal, Base
from auth import create_token, verify_password, get_current_user

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

from fastapi import FastAPI
from fastapi.responses import RedirectResponse

app = FastAPI(title="Lab 2 API")

# Редірект з кореня на Swagger UI
@app.get("/", include_in_schema=False)
async def redirect_to_docs():
    return RedirectResponse(url="/docs")

# 🔑 REGISTER
@app.post("/register", status_code=201)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

# 🔑 LOGIN
@app.post("/login")
def login(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, user.username)
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({"sub": db_user.username})
    return {"access_token": token, "token_type": "bearer"}


# 📌 CREATE TASK
@app.post("/tasks", status_code=201)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    user = crud.get_user_by_username(db, current_user)
    return crud.create_task(db, task, user.id)


# 📌 GET TASKS (pagination + filter + sort)
@app.get("/tasks")
def read_tasks(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 10,
    title: str = Query(None),
    sort: str = Query(None, description="asc or desc")
):
    return crud.get_tasks(db, skip, limit, title, sort)


# 📌 GET ONE TASK
@app.get("/tasks/{task_id}")
def read_task(task_id: int, db: Session = Depends(get_db)):
    task = crud.get_task(db, task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


# 📌 UPDATE TASK
@app.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    task: schemas.TaskCreate,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    updated = crud.update_task(db, task_id, task)
    if not updated:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated


# 📌 DELETE TASK
@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: str = Depends(get_current_user)
):
    deleted = crud.delete_task(db, task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return


# 💬 ADD COMMENT
@app.post("/tasks/{task_id}/comments", status_code=201)
def add_comment(task_id: int, comment: schemas.CommentCreate, db: Session = Depends(get_db)):
    return crud.create_comment(db, comment, task_id)


# 💬 DELETE COMMENT
@app.delete("/comments/{comment_id}", status_code=204)
def delete_comment(comment_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_comment(db, comment_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Comment not found")
    return
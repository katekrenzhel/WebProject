# 🧪 Laboratory Work #2 — REST API (FastAPI)

## 📌 Description

This project implements a RESTful API using **FastAPI**.
The API provides CRUD operations for managing users, tasks, and comments with authentication.

---

## 🎯 Objectives

* Build a REST API with clear structure
* Implement relationships between entities
* Support CRUD operations
* Add pagination, filtering, and sorting
* Use proper HTTP methods and status codes

---

## 🛠 Technologies Used

* Python
* FastAPI
* SQLAlchemy
* SQLite
* JWT Authentication
* Uvicorn

---

## 📊 Entities

### 👤 User

* id
* username
* password

### 📌 Task

* id
* title
* description
* owner_id

### 💬 Comment

* id
* text
* task_id

---

## 🔗 Relationships

* One User → Many Tasks
* One Task → Many Comments

---

## 🚀 How to Run

### 1. Clone repository

```bash
git clone https://github.com/your-username/fullstack-course-project.git
cd fullstack-course-project/lab2_api
```

### 2. Create virtual environment (optional but recommended)

```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run server

```bash
uvicorn main:app --reload
```

---

## 📄 API Documentation

Swagger UI:
👉 http://127.0.0.1:8000/docs

---

## 🔐 Authentication

1. Register a new user:

```
POST /register
```

2. Login:

```
POST /login
```

3. Copy access_token

4. Click **Authorize** in Swagger and paste:

```
Bearer YOUR_TOKEN
```

---

## 📌 API Endpoints

### 👤 Auth

* POST `/register` — create user
* POST `/login` — login and get token

---

### 📌 Tasks

* GET `/tasks` — get tasks (pagination, filtering, sorting)
* GET `/tasks/{id}` — get single task
* POST `/tasks` — create task
* PUT `/tasks/{id}` — update task
* DELETE `/tasks/{id}` — delete task

---

### 💬 Comments

* POST `/tasks/{task_id}/comments` — add comment
* DELETE `/comments/{id}` — delete comment

---

## 🔍 Features

### ✅ Pagination

```
/tasks?skip=0&limit=10
```

### ✅ Filtering

```
/tasks?title=test
```

### ✅ Sorting

```
/tasks?sort=asc
/tasks?sort=desc
```

---

## 📬 Example Request

### Create Task

```
POST /tasks
{
  "title": "Test Task",
  "description": "Test Description"
}
```

---

## ✅ HTTP Status Codes

* 200 — OK
* 201 — Created
* 204 — No Content
* 400 — Bad Request
* 401 — Unauthorized
* 404 — Not Found

---

## 📦 Project Structure

```
lab2_api/
 ├── main.py
 ├── models.py
 ├── schemas.py
 ├── crud.py
 ├── auth.py
 ├── database.py
 ├── requirements.txt
 └── README.md
```

---

## 📤 How to Push to GitHub

### 1. Initialize git

```bash
git init
```

### 2. Add files

```bash
git add .
```

### 3. Commit

```bash
git commit -m "Lab 2 - FastAPI REST API"
```

### 4. Add remote repository

```bash
git remote add origin https://github.com/your-username/fullstack-course-project.git
```

### 5. Push

```bash
git branch -M main
git push -u origin main
```

---

## 🎥 Demo

You can demonstrate:

* Registration & login
* Creating tasks
* Filtering & sorting
* Adding comments
* Deleting tasks

---

## 🧠 Conclusion

This lab demonstrates building a REST API with authentication, relational data, and advanced querying features using FastAPI.

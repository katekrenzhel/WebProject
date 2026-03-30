# 🧪 Laboratory Work #3 — Frontend Application (React)

## 📌 Description

This project implements a frontend application using **React** that connects to a FastAPI backend.
The application allows users to log in, manage tasks, and view task details.

---

## 🎯 Objectives

* Create a frontend with multiple pages
* Implement authentication
* Use global/shared state
* Connect to backend API
* Handle errors and navigation

---

## 🛠 Technologies Used

* React
* React Router
* Axios
* Context API

---

## 📄 Pages

* Login Page
* Tasks Page (view, create, delete)
* Task Details Page

---

## 🔐 Features

* Authentication with JWT token
* Token stored in localStorage
* Protected routes (PrivateRoute)
* Global state using Context API
* Create and delete tasks
* View task details and comments
* Logout functionality
* Error handling and loading states

---

## 🚀 How to Run

### 1. Navigate to project folder

```bash
cd lab3_frontend
```

### 2. Install dependencies

```bash
npm install
```

### 3. Start application

```bash
npm start
```

---

## 🌐 Backend Requirement

Make sure the backend (Lab 2) is running:

http://127.0.0.1:8000

---

## 📦 Project Structure

```bash
src/
 ├── api.js
 ├── context.js
 ├── App.js
 ├── components/
 │    ├── Navbar.js
 │    └── PrivateRoute.js
 ├── pages/
      ├── Login.js
      ├── Tasks.js
      └── TaskDetails.js
```

---

## 🔄 API Integration

The app communicates with backend using Axios.

Authorization header:

```bash
Authorization: Bearer TOKEN
```

---


## 🎥 Demo

You can demonstrate:

* Login
* Creating tasks
* Deleting tasks
* Viewing task details
* Navigation between pages

---

## 🧠 Conclusion

This lab demonstrates building a frontend application with authentication, routing, state management, and API integration.

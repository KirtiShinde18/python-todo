# 📝 Todo API Application

A simple and efficient REST API built with Flask for managing daily tasks. This project demonstrates the basic CRUD (Create, Read, Update, Delete) operations using Flask routes.

## 🚀 Features

* Create a new todo
* Read all todos
* Update an existing todo
* Delete a todo
* Simple RESTful API structure
* Beginner-friendly Flask project

## 🛠️ Tech Stack

* Python 3
* Flask

## 📦 Installation

### Clone the repository

```bash
git clone https://github.com/your-username/todo-api.git
cd todo-api
```

### Create virtual environment

```bash
python3 -m venv venv
```

### Activate virtual environment

**Mac/Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### Install dependencies

```bash
pip install flask
```

## ▶️ Run the Application

```bash
python app.py
```

Server will start at:

```text
http://127.0.0.1:5000
```

---

## 📚 API Endpoints

### Home Route

```http
GET /
```

Response:

```json
{
  "message": "App Running Successfully 🚀"
}
```

---

### Create Todo

```http
POST /todo/create
```

Response:

```json
{
  "message": "Todo created successfully ✅"
}
```

---

### Read Todos

```http
GET /todos
```

Response:

```json
{
  "message": "Todo read successfully 👀"
}
```

---

### Update Todo

```http
PUT /todo/modify
```

Response:

```json
{
  "message": "Todo updated successfully ✏️"
}
```

---

### Delete Todo

```http
DELETE /todo/remove
```

Response:

```json
{
  "message": "Todo deleted successfully 🗑️"
}
```

## 📁 Project Structure

```text
todo-api/
│
├── app.py
├── README.md
├── requirements.txt
└── venv/
```

## 🎯 Learning Objectives

This project helps beginners understand:

* Flask application setup
* Route creation
* HTTP methods (GET, POST, PUT, DELETE)
* REST API fundamentals
* Backend development basics

## 👨‍💻 Author

Developed with Python and Flask as a learning project.

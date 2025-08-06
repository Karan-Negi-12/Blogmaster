# BlogMaster

This is a full-stack blogging website built with React, Django, MySQL, and Redis.

## Features

- User authentication (signup/login)
- Admin authentication (separate login)
- CRUD functionality for blog posts (admin only)
- Visitor statistics (admin only)
- Redis caching for blog posts and visitor stats

## Project Structure

```
/BlogMaster
├── /frontend  (React)
└── /backend   (Django)
```

## Setup Instructions

### Backend

1.  **Navigate to the backend directory:**
    ```bash
    cd C:\Users\negid\Desktop\BlogMaster\backend
    ```

2.  **Create and activate the virtual environment:**
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up the database:**
    - Make sure you have MySQL installed and running.
    - Create a database named `blogmaster`.
    - Create a `.env` file in the `backend` directory with the following content:
      ```
      DB_NAME=blogmaster
      DB_USER=your_mysql_user
      DB_PASSWORD=your_mysql_password
      DB_HOST=localhost
      DB_PORT=3306
      ```

5.  **Run the database migrations:**
    ```bash
    python manage.py migrate
    ```

6.  **Create a superuser:**
    ```bash
    python manage.py createsuperuser
    ```

7.  **Start the backend server:**
    ```bash
    python manage.py runserver
    ```

### Frontend

1.  **Navigate to the frontend directory:**
    ```bash
    cd C:\Users\negid\Desktop\BlogMaster\frontend
    ```

2.  **Install the dependencies:**
    ```bash
    npm install
    ```

3.  **Start the frontend server:**
    ```bash
    npm start
    ```

## Redis Setup

1.  **Install Redis:**
    - **Windows:** Download and install Redis from the official website or use a package manager like Chocolatey.
    - **macOS/Linux:** Use a package manager like Homebrew or apt.

2.  **Start the Redis server:**
    ```bash
    redis-server
    ```

## API Documentation

The API is built with Django REST Framework and provides the following endpoints:

- `/api/users/` (POST for signup)
- `/api/token/` (POST for login)
- `/api/token/refresh/` (POST to refresh token)
- `/api/posts/` (GET for all posts, POST for creating a post)
- `/api/posts/<id>/` (GET, PUT, DELETE for a single post)
- `/api/logs/` (GET for visitor logs)


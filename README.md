# Todo API

A simple FastAPI-based Todo application with user and task management CRUD operations.

## Features

- **User Management**: Create, read, update, and delete users
- **Task Management**: Create, read, update, and delete tasks
- **Task Completion**: Mark tasks as completed
- **User Tasks**: Get all tasks for a specific user
- **In-memory Storage**: Data stored in memory (no database required)

## Installation

### Prerequisites
- Python 3.8+
- pip

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/api_project.git
cd api_project
```

2. Create a virtual environment:
```bash
python -m venv .venv
.venv\Scripts\activate  # On Windows
# or
source .venv/bin/activate  # On macOS/Linux
```

3. Install dependencies:
```bash
pip install fastapi uvicorn
```

## Running the Server

```bash
uvicorn backend.app:app --reload
```

The API will be available at `http://127.0.0.1:8000`

## API Endpoints

### Health Check
- `GET /` - Welcome message

### Users
- `GET /users` - Get all users
- `POST /users` - Create a new user
- `GET /users/{user_id}` - Get a specific user
- `PUT /users/{user_id}` - Update a user
- `DELETE /users/{user_id}` - Delete a user

### Tasks
- `GET /tasks` - Get all tasks
- `POST /tasks` - Create a new task
- `GET /tasks/{task_id}` - Get a specific task
- `PUT /tasks/{task_id}` - Update a task
- `PATCH /tasks/{task_id}/complete` - Mark task as completed
- `DELETE /tasks/{task_id}` - Delete a task
- `GET /users/{user_id}/tasks` - Get all tasks for a user

## Example Usage

### Create a User
```bash
curl -X POST "http://127.0.0.1:8000/users" \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com"}'
```

### Create a Task
```bash
curl -X POST "http://127.0.0.1:8000/tasks" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "description": "Milk, eggs, bread", "user_id": 1}'
```

### Mark Task as Completed
```bash
curl -X PATCH "http://127.0.0.1:8000/tasks/1/complete"
```

## Project Structure

```
api_project/
├── backend/
│   ├── __init__.py
│   └── app.py           # Main FastAPI application
├── client/
│   └── api_client.py    # API client utilities
├── test_client.py       # Test client
├── .gitignore
├── README.md
└── requirements.txt
```

## License

This project is open source and available under the MIT License.

# Project Management REST API

A RESTful backend API built with **Django**, **Django REST Framework (DRF)**, and **Djoser** for managing users, projects, and tasks. It features token-based authentication, custom user profile serialization, role-based access permissions, and a data-seeding management command.

## Tech Stack
- **Backend:** Python, Django, Django REST Framework
- **Authentication:** DRF Token Authentication, Djoser
- **Database:** SQLite
- **Testing:** Postman (collection globals included in `postman/globals/`)

## Features
- **Token Authentication & User Profiles:** User registration, login/logout, and profile retrieval (`/v1/auth/users/me/`) via Djoser with custom serializers exposing `role`, `full_name`, and `status`.
- **Role-Based Project Management:** Custom `IsProjectManager` permission class restricting project creation (`POST`) to users with the `project_manager` role while allowing authenticated users to view projects.
- **Task CRUD Endpoints:** DRF `ModelViewSet` and `DefaultRouter` providing full list, retrieve, create, update, partial update, and delete operations for tasks.
- **Seed Data Management Command:** Custom Django command (`load_part_2_data`) to populate initial projects and tasks for testing.

## API Endpoints

### Authentication & Users (`/v1/auth/`)
| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/v1/auth/users/` | Public | Register a new user (`username`, `password`, `email`, `full_name`, `role`, `status`) |
| `POST` | `/v1/auth/token/login/` | Public | Obtain an authentication token |
| `GET` | `/v1/auth/users/me/` | Authenticated | Retrieve the current user's profile |

### Projects & Tasks (`/v1/api/`)
| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/v1/api/projects/` | Authenticated | List all projects |
| `GET` | `/v1/api/projects/<id>/` | Authenticated | Retrieve a specific project by ID |
| `POST` | `/v1/api/projects/` | `project_manager` only | Create a new project |
| `GET`, `POST` | `/v1/api/tasks/` | Authenticated | List all tasks or create a new task |
| `GET`, `PATCH`, `PUT`, `DELETE` | `/v1/api/tasks/<id>/` | Authenticated | Retrieve, update, or delete a specific task |

*All protected endpoints expect the header:* `Authorization: Token <auth_token>`

## Setup & Local Run
1. Clone the repository and enter the project directory:
   ```bash
   git clone [https://github.com/peoplesmilitia/Django-REST-API.git](https://github.com/peoplesmilitia/Django-REST-API.git)
   cd Django-REST-API
   ```
2. Create and activate a virtual environment, then install dependencies:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   # source venv/bin/activate  # macOS/Linux
   pip install -r requirements.txt
   ```
3. Run migrations and seed initial project/task data:
   ```bash
   cd assignment_4_project
   python manage.py migrate
   python manage.py load_part_2_data
   ```
4. Start the development server:
   ```bash
   python manage.py runserver
   ```
5. Test endpoints in **Postman** against `http://localhost:8000/`.

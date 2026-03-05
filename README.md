## Django CRUD API Demo

This repository contains 
that demonstrates API development and full CRUD functionality for a single resource: `Task`.

The goal is to be:
- **Small** enough to understand quickly
- **Explicit** enough to showcase architecture and design decisions
- **Practical** enough that you can run it locally and hit real endpoints

---

### 1. Domain & Architecture Overview

- **Domain model**: A `Task` in a simple todo list.
  - Fields: `title`, `description`, `is_completed`, `created_at`, `updated_at`.
- **Architecture style**: Classic Django project with a single app `api` and DRF-based views.
- **Layering inside `api`**:
  - `models.py`: Domain model (`Task`).
  - `serializers.py`: Mapping between `Task` and JSON.
  - `views.py`: DRF generic class-based views implementing CRUD.
  - `urls.py`: API routes under `/api/`.
  - `admin.py`: Admin configuration for quick inspection/editing.

**Project layout** (simplified):

```text
apiproject/           # Django project config
  __init__.py
  settings.py         # Installed apps, DB, DRF config
  urls.py             # Root URLConf, mounts /api/
  asgi.py / wsgi.py

api/                  # Application implementing the CRUD API
  __init__.py
  models.py           # Task model
  serializers.py      # TaskSerializer
  views.py            # TaskListCreateView, TaskRetrieveUpdateDestroyView
  urls.py             # /tasks/ and /tasks/<id>/ routes
  admin.py            # Task registration in Django admin

manage.py             # Django management entrypoint
requirements.txt      # Django + DRF versions
README.md             # This file
```

---

### 2. Setup & Running Locally

#### 2.1. Install dependencies

From the project root (`/home/idx-hub/Documents/test /web` in this environment):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

> On some Debian/Ubuntu systems you may need:
> `sudo apt install python3-venv`

#### 2.2. Database migrations

Apply migrations (this uses SQLite by default, configured in `apiproject/settings.py`):

```bash
python manage.py makemigrations api
python manage.py migrate
```

#### 2.3. Create a superuser (optional, for admin)

```bash
python manage.py createsuperuser
```

#### 2.4. Run the development server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/api/`.

---

### 3. Domain Model: `Task`

Defined in `api/models.py`:

- **Fields**
  - `title` (`CharField`): Short, human-friendly description of the task.
  - `description` (`TextField`, optional): Longer details.
  - `is_completed` (`BooleanField`): Marks completion status.
  - `created_at` (`DateTimeField`, `auto_now_add=True`): Creation timestamp.
  - `updated_at` (`DateTimeField`, `auto_now=True`): Last-modified timestamp.

- **Behavior**
  - `Meta.ordering = ["-created_at"]`: Recent tasks first.
  - `__str__`: Returns `"title (done|pending)"` for readable logs/admin display.

This intentionally mirrors a common real-world pattern (a todo/task object) while
staying small enough for a demo.

---

### 4. API Design & Endpoints

#### 4.1. Technology choices

- **Django REST Framework** for:
  - Clear separation of concerns via serializers and view classes.
  - Browsable API for quick manual inspection.
  - Generic views to avoid unnecessary boilerplate.

#### 4.2. Routes

All API endpoints are mounted under `/api/` (see `apiproject/urls.py` and `api/urls.py`).

- **List & Create Tasks**
  - **URL**: `GET /api/tasks/`
  - **URL**: `POST /api/tasks/`
  - **View**: `TaskListCreateView` (DRF `ListCreateAPIView`)

- **Retrieve, Update, Delete a Task**
  - **URL**: `GET /api/tasks/<id>/`
  - **URL**: `PUT /api/tasks/<id>/`
  - **URL**: `PATCH /api/tasks/<id>/`
  - **URL**: `DELETE /api/tasks/<id>/`
  - **View**: `TaskRetrieveUpdateDestroyView` (DRF `RetrieveUpdateDestroyAPIView`)

#### 4.3. JSON representations

**Task object structure**:

```json
{
  "id": 1,
  "title": "Write project documentation",
  "description": "Document the Django CRUD API demo project.",
  "is_completed": false,
  "created_at": "2026-03-05T12:00:00Z",
  "updated_at": "2026-03-05T12:00:00Z"
}
```

##### Create a task (POST `/api/tasks/`)

Request body:

```json
{
  "title": "Write documentation",
  "description": "Explain architecture and CRUD endpoints.",
  "is_completed": false
}
```

Successful response: `201 Created` with the created task, including `id`, `created_at`, and `updated_at`.

##### List tasks (GET `/api/tasks/`)

Response: `200 OK`

```json
[
  {
    "id": 1,
    "title": "Write documentation",
    "description": "Explain architecture and CRUD endpoints.",
    "is_completed": false,
    "created_at": "2026-03-05T12:00:00Z",
    "updated_at": "2026-03-05T12:00:00Z"
  }
]
```

##### Retrieve a single task (GET `/api/tasks/1/`)

Response: `200 OK` with a single task object.

##### Update a task (PUT or PATCH `/api/tasks/1/`)

Example (partial update via PATCH):

```json
{
  "is_completed": true
}
```

Response: `200 OK` with the updated task.

##### Delete a task (DELETE `/api/tasks/1/`)

Response: `204 No Content` on success.

---

### 5. Example `curl` Commands

Assuming the server is running at `http://127.0.0.1:8000`:

- **Create a task**

```bash
curl -X POST http://127.0.0.1:8000/api/tasks/ \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Test the API",
    "description": "Use curl to hit all CRUD endpoints.",
    "is_completed": false
  }'
```

- **List tasks**

```bash
curl http://127.0.0.1:8000/api/tasks/
```

- **Retrieve a specific task**

```bash
curl http://127.0.0.1:8000/api/tasks/1/
```

- **Update a task**

```bash
curl -X PATCH http://127.0.0.1:8000/api/tasks/1/ \
  -H "Content-Type: application/json" \
  -d '{"is_completed": true}'
```

- **Delete a task**

```bash
curl -X DELETE http://127.0.0.1:8000/api/tasks/1/
```

---

### 6. Admin Interface

The `Task` model is registered with Django admin in `api/admin.py`.

Once you have created a superuser and started the server:

- Go to `http://127.0.0.1:8000/admin/`
- Log in with your superuser credentials.
- You will see a **Tasks** section where you can:
  - Create, edit, and delete tasks.
  - Filter by completion status and creation date.
  - Search by `title` or `description`.

This provides a quick way to inspect data and verify that the API and ORM
interaction are behaving as expected.

---

### 7. Design Decisions & Trade-offs

- **Single resource (`Task`)**:
  - Focuses attention on the API mechanics (CRUD, serialization, routing)
    rather than a complex domain.
  - Easy to extend later (e.g., add `Project`, `Tag`, user ownership).

- **DRF generic views vs. viewsets**:
  - **Chosen**: `ListCreateAPIView` and `RetrieveUpdateDestroyAPIView`.
    - Pros: Very explicit mapping of URL to behavior, easier to reason about
      for someone reading the code for the first time.
  - **Alternative**: ViewSets + Routers.
    - Would further reduce boilerplate but can feel more "magic" for a demo.

- **SQLite for persistence**:
  - Zero configuration, file-based DB.
  - Suitable for demos and small projects; can be swapped for Postgres/MySQL
    by changing `DATABASES` in `settings.py`.

- **JSON-focused API**:
  - Renderer/parsers in `REST_FRAMEWORK` are oriented toward JSON.
  - Browsable API is still enabled for convenience during manual testing.

---

### 8. How to Extend This Project

Some natural next steps if you wanted to grow this demo:

- Add **authentication** (e.g., token or JWT) and make tasks user-specific.
- Implement **filtering & searching** (e.g., by completion status or date range).
- Add **pagination** for large task lists.
- Introduce **tests** (e.g., using `pytest` or Django's test framework) that:
  - Create tasks via the API.
  - Assert behavior of each CRUD endpoint.
- Add **OpenAPI/Swagger** documentation using `drf-spectacular` or `drf-yasg`.

This project is intentionally small, so any of the above can be layered on
without major refactors.


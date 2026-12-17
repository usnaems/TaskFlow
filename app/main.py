from contextlib import asynccontextmanager
from pathlib import Path

from alembic import command
from alembic.config import Config
from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.database import SessionLocal
from app import models

BASE_DIR = Path(__file__).resolve().parent
ROOT_DIR = BASE_DIR.parent

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


@asynccontextmanager
async def lifespan(app: FastAPI):
    alembic_cfg = Config(str(ROOT_DIR / "alembic.ini"))
    command.upgrade(alembic_cfg, "head")
    yield


app = FastAPI(
    title="TaskFlow",
    version="0.0.7",
    lifespan=lifespan,
)

app.mount(
    "/static",
    StaticFiles(directory=str(BASE_DIR / "static")),
    name="static"
)


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "product_name": "TaskFlow",
            "version": app.version
        },
    )


@app.get("/tasks", response_class=HTMLResponse)
def tasks_page(request: Request, priority: str = "all"):

    if priority not in {"all", "low", "normal", "high"}:
        priority = "all"

    with SessionLocal() as db:
        query = db.query(models.Task)

        if priority != "all":
            query = query.filter(
                models.Task.priority == priority
            )

        tasks = query.order_by(models.Task.id).all()

    return templates.TemplateResponse(
        request=request,
        name="tasks.html",
        context={
            "tasks": tasks,
            "selected_priority": priority,
            "version": app.version
        },
    )

@app.get("/notifications", response_class=HTMLResponse)
def notifications_page(request: Request):
    with SessionLocal() as db:
        notifications = (
            db.query(models.Notification)
            .order_by(models.Notification.created_at.desc())
            .all()
        )

    return templates.TemplateResponse(
        request=request,
        name="notifications.html",
        context={
            "notifications": notifications,
            "version": app.version
        },
    )

@app.post("/notifications/{notification_id}/read")
def mark_notification_as_read(notification_id: int):
    with SessionLocal() as db:
        notification = db.get(
            models.Notification,
            notification_id
        )

        if notification is not None:
            notification.is_read = True
            db.commit()

    return RedirectResponse(
        url="/notifications",
        status_code=303
    )

@app.get("/tasks/new", response_class=HTMLResponse)
async def new_task_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="task_new.html",
        context={
            "error": None,
            "version": app.version
        },
    )

@app.post("/tasks/new", response_class=HTMLResponse)
def create_task(
    request: Request,
    title: str = Form(...),
    description: str = Form(""),
    priority: str = Form("normal"),
):
    title = title.strip()
    if priority not in {"low", "normal", "high"}:
        priority = "normal"

    if not title:
        return templates.TemplateResponse(
            request=request,
            name="access_denied.html",
            context={
                "reason": "Нельзя создать задачу без названия.",
                "version": app.version
            },
            status_code=400,
        )
    if len(title) > 200:
        return templates.TemplateResponse(
            request=request,
            name="access_denied.html",
            context={
                "reason": "Название задачи не должно превышать 200 символов.",
                "version": app.version
            },
            status_code=400,
        )
    with SessionLocal() as db:
        task = models.Task(
            title=title,
            description=description.strip(),
            priority=priority,
        )
        db.add(task)
        db.flush()

        notification = models.Notification(
            message=f'Задача «{task.title}» успешно создана.',
            task_id=task.id,
        )
        db.add(notification)
        db.commit()

    return RedirectResponse(url="/tasks", status_code=303)

@app.get("/access-denied", response_class=HTMLResponse)
async def access_denied(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="access_denied.html",
        context={
            "reason": "Доступ к действию отклонён из-за некорректных данных.",
            "version": app.version
        },
        status_code=400,
    )

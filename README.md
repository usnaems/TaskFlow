# TaskFlow

TaskFlow — веб-приложение для управления задачами и совместной работы команды.

## Версия

0.0.4

## Технологии

- Python 3.15
- FastAPI 0.115.12
- Uvicorn 0.34.2
- Jinja2 3.1.6
- SQLAlchemy 2.0.44
- PostgreSQL 18
- Bootstrap 5.3.3
- Docker, Docker Compose

## Запуск

Репозиторий: https://github.com/usnaems/TaskFlow
Ветка: lab4
Pull Request: https://github.com/usnaems/TaskFlow/pull/<номер>
Образ: danildol/taskflow:0.0.4

```bash
git clone -b lab4 https://github.com/usnaems/TaskFlow
cd TaskFlow
docker compose up -d
```

Сайт: http://localhost:8080

Остановить:

```bash
docker compose down
```

## Статус

Разработка продолжается. Версия 0.0.4 — оформленный интерфейс на Bootstrap, данные хранятся в PostgreSQL.
# TaskFlow

## Описание
TaskFlow — веб-приложение для управления задачами и совместной работы команды.

## Функции
- Создание задачи с названием, описанием и приоритетом (низкий/обычный/высокий).
- Просмотр списка задач с приоритетом.
- Автоматическое уведомление при создании задачи, страница `/notifications`.
- Отклонение задачи без названия (страница `/access-denied`).

## Правила
- Название задачи обязательно, иначе задача не создаётся.
- Приоритет — одно из значений: `low`, `normal`, `high`. По умолчанию `normal`.
- Уведомление создаётся автоматически и связано с задачей.

## Технологии
- Python 3.15, FastAPI 0.115.12, Uvicorn 0.34.2, Jinja2 3.1.6
- SQLAlchemy 2.0.44, Alembic 1.13.3, PostgreSQL 18
- Bootstrap 5.3.3, Docker, Docker Compose

## Запуск

Репозиторий: https://github.com/usnaems/TaskFlow
Ветка: lab6
Pull Request: https://github.com/usnaems/TaskFlow/pull/<номер>
Образ: danildol/taskflow:0.0.6

```bash
git clone -b lab5 https://github.com/usnaems/TaskFlow
cd TaskFlow
docker compose up -d

git checkout lab6
docker compose up -d

docker compose run --rm backup
docker compose down -v
docker compose up -d db
docker compose run --rm restore
docker compose up -d
```

Сайт: http://localhost:8080

## Резервная копия и восстановление

Создать копию:
```bash
docker compose run --rm backup
```

Файл: `backup/app.sql`.

Восстановить из копии:
```bash
docker compose down -v
docker compose up -d db
docker compose run --rm restore
docker compose up -d
```

## Версии
Полный список изменений — [CHANGELOG.md](CHANGELOG.md).
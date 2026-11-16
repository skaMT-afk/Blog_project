# Django Blog

Пет-проект на Python и Django. Гости могут читать посты, искать по заголовкам, фильтровать публикации по тегам и оставлять комментарии. После входа пользователь может публиковать свои посты в Markdown с тегами и редактировать профиль.

- Регистрация, вход, смена и сброс пароля. Вход через GitHub и Google включается при настройке OAuth.
- Пагинация, связанные посты, sitemap и управление постами через Django Admin.
- Поиск по подстроке в SQLite и триграммный поиск по заголовкам в PostgreSQL.

## Запуск на Windows

Нужен Python 3.12 или 3.13. Откройте PowerShell в каталоге с `manage.py`:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(50))"
```

Вставьте строку из последней команды после `DJANGO_SECRET_KEY=` в файле `.env`. Затем выполните:

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py runserver
```

Откройте [блог](http://127.0.0.1:8000/), зарегистрируйтесь и войдите. Нажмите **New post**, добавьте заголовок, текст и теги `Django, Python`, затем нажмите **Publish**. Пост должен открыться по новому адресу и появиться в ленте. Обычная учётная запись может создавать посты. Для доступа к админке нужна отдельная команда:

```powershell
.\.venv\Scripts\python.exe manage.py createsuperuser
```

Письма при локальном запуске выводятся в терминал сервера. Начальная база пустая.

## PostgreSQL, OAuth и SMTP

- **PostgreSQL.** Создайте локальную базу и заполните `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST` и `POSTGRES_PORT` в `.env`. Выполните `manage.py migrate` заново для этой базы. Миграция включает `pg_trgm`, если у роли есть права на создание расширения. Для запуска тестов с PostgreSQL роли также нужны права на создание тестовой базы.
- **OAuth.** Заполните пару `GITHUB_KEY` и `GITHUB_SECRET` или `GOOGLE_KEY` и `GOOGLE_SECRET`. Укажите callback в настройках провайдера, например `http://127.0.0.1:8000/oauth/complete/github/` или `http://127.0.0.1:8000/oauth/complete/google-oauth2/`. Открывайте блог через тот же хост, который указан в callback.
- **SMTP.** Для отправки через сервер с STARTTLS задайте `SMTP_HOST`, `SMTP_PORT`, `SMTP_USERNAME`, `SMTP_PASSWORD` и `DEFAULT_FROM_EMAIL`.

# Django Blog

Блог на Django и SQLite. Посты создаются в Django Admin и появляются в блоге после публикации. Посетители могут читать посты, оставлять комментарии и делиться ссылкой через форму отправки письма. Теги хранятся через django-taggit, список постов разбит на страницы.

## Локальный запуск в Windows

Понадобится Python 3.12 или новее. Открой PowerShell в папке с `manage.py` и выполни команды:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
$env:DJANGO_SECRET_KEY = (.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(50))")
$env:DJANGO_DEBUG = "1"
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
.\.venv\Scripts\python.exe manage.py runserver
```

Переменные окружения действуют в текущем окне PowerShell. При запуске из нового окна задай их снова.

- [Блог](http://127.0.0.1:8000/)
- [Django Admin](http://127.0.0.1:8000/admin/)

После запуска создай пост в админке, укажи автора и выбери статус `Published`. Письма из формы «Share this post» выводятся в терминал сервера.

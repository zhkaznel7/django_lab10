# Лабораторная работа №10

CRUD для студентов и преподавателей. Интерфейс на казахском языке. Данные хранятся в SQLite.

В PowerShell из папки с `manage.py`:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py runserver 8004
```

Студенты: http://127.0.0.1:8004/  
Преподаватели: http://127.0.0.1:8004/teachers/

Для пустой базы можно загрузить демонстрационные записи:

```powershell
.\.venv\Scripts\python.exe manage.py loaddata demo
```

Для проверки проекта:

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

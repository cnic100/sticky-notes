# Sticky Notes

A local Django task board. Select a card to edit it, check Done to complete it or uncheck to reopen it. Search looks in both title and content. Open tasks appear first.

## Run locally

Use Python 3.14. From this directory in PowerShell run

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python project/manage.py migrate
.\.venv\Scripts\python project/manage.py test notes -v 2
.\.venv\Scripts\python project/manage.py runserver
```

Open http://127.0.0.1:8000/ and select New note. SQLite stores notes in project/db.sqlite3. This is a single shared board with development settings and no login. Keep the server local.

See [design diagrams](Design.md) and [test results](Tests.txt).

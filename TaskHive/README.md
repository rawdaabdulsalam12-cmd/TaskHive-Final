# TaskHive

Django + PostgreSQL freelancing platform: users post tasks, other users bid to complete them.

## Setup (run this locally, not in this chat)

1. Create and activate a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate      (Windows)
   source venv/bin/activate   (Mac/Linux)
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. In `taskhive/settings.py`, set your real PostgreSQL `NAME`, `USER`, `PASSWORD`
   (same database/user you already created in the lab).

4. Create the database tables:
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

5. Create an admin account (optional, for `/admin/`):
   ```
   python manage.py createsuperuser
   ```

6. Run the server:
   ```
   python manage.py runserver
   ```

7. Open http://127.0.0.1:8000/

## Optional AI feature

Set an environment variable `OPENAI_API_KEY` (or paste your key directly into
`OPENAI_API_KEY` in `settings.py`) to enable the real AI risk-assessment
feature. Without a key, the app still runs fine and shows a placeholder
message instead.

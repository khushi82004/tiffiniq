1. Install Python 3.10+
2. In this folder:  python -m venv venv
   Windows: venv\Scripts\activate    Mac/Linux: source venv/bin/activate
3. pip install -r requirements.txt
4. uvicorn main:app --reload
5. The terminal prints the admin password on first run. Open http://127.0.0.1:8000

Database: SQLite file by default. For PostgreSQL set DATABASE_URL=postgresql://user:password@localhost:5432/tiffiniq
Forgot the admin password (SQLite): delete tiffiniq.db (this also deletes all data) and start again.

Quick start: double-click run.bat (Windows) or run: sh run.sh (Mac/Linux)
sample_orders.csv: try it on the Import data page.
demo-without-backend.html: opens directly in a browser, no login, data stays in that browser (needs internet for charts).

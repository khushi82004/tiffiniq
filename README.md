# TiffinIQ: Food Delivery Business Analytics Platform

A web application that turns food delivery order data into dashboards, KPIs and business insights.

**Live demo:** https://tiffiniq.onrender.com

> Login is required. The app runs on a free hosting plan, so the first request after a period of inactivity can take about a minute.

## Features

- **Dashboard:** orders, revenue, profit, average order value, delivery and cancellation KPIs
- **Sales, customer, restaurant and delivery analytics:** charts, filters and RFM segmentation
- **Data management:** add, edit, delete, search and sort orders
- **Import and export:** CSV, Excel and JSON import with preview, Append and Upsert modes; CSV and Excel export
- **Insights and forecast:** data-based suggestions, 7-day revenue trend estimate and profit calculator
- **Smart tools:** peak hour heatmap, cohort table, delivery time predictor, what-if calculator and data cleaning
- **Authentication:** JWT login with role-based permissions

## User roles

| Role | View and export | Change order data | Create users |
|---|---|---|---|
| Admin | Yes | Yes | Yes |
| Data Analyst | Yes | Yes | No |
| Business Manager | Yes | No | No |

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript, Chart.js, SheetJS |
| Backend | Python, FastAPI, SQLAlchemy |
| Database | PostgreSQL (production), SQLite (local) |
| Authentication | JWT, PBKDF2 password hashing |
| Hosting | Render |

## Run locally (Windows)

```powershell
git clone https://github.com/khushi82004/tiffiniq.git
cd tiffiniq
python -m venv venv
.\venv\Scripts\python -m pip install -r requirements.txt
.\venv\Scripts\python -m uvicorn main:app --reload
```

Open http://127.0.0.1:8000. On the first run, the terminal prints the `admin` password unless `ADMIN_PASSWORD` is set.

## Environment variables

| Name | Purpose |
|---|---|
| `DATABASE_URL` | PostgreSQL connection string (SQLite is used if not set) |
| `ADMIN_PASSWORD` | Password for the `admin` account |
| `JWT_SECRET` | Key used to sign login tokens |

Never commit real passwords or connection strings to the repository.

## Project structure

```
main.py                     FastAPI backend
static/login.html           Login page
static/dashboard.html       Analytics dashboard
sample_orders.csv           Sample data for import
demo-without-backend.html   Browser-only demo
requirements.txt            Python dependencies
```

## Limitations and future work

- Orders are stored as JSON in a single table; a normalized schema is planned.
- Simultaneous edits by two users are not merged (the last save wins).
- Upload history and cleaning logs are stored in the browser.
- Planned: Scikit-learn models, city map, formatted PDF reports and audit logs.

## Author

[khushi82004](https://github.com/khushi82004)
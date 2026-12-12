# 💰 Uni Expense Tracker

A web app that helps university students record daily spending and stay within their monthly budgets.

🔗 **Live demo:** https://uni-expense-tracker.onrender.com

Create a free account to try it. The first visit can take about a minute while the server wakes up.

## ✨ Features
- Sign up, log in and log out
- Create your own categories, such as food, transport and books
- Add and delete expenses
- Set a monthly limit for each category
- See this month's progress bars, which turn red when you go over
- Each user's dashboard shows only their own data

## 🛠️ Tech stack
- **Front end:** HTML and CSS (Django templates)
- **Back end:** Python and Django
- **Database:** SQLite for local development, PostgreSQL (Neon) online
- **Deployment:** Render, Gunicorn and WhiteNoise

## 🚀 Run it locally

You need Git and Python 3.12 or newer.

```bash
git clone https://github.com/fikirtedata/uni-expense-tracker.git
cd uni-expense-tracker
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
export DEBUG=True               # Windows PowerShell: $env:DEBUG="True"
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000

## ⚙️ Deploy on Render
- **Build command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
- **Start command:** `gunicorn config.wsgi:application`
- **Environment variables:** `SECRET_KEY` (required) and `DATABASE_URL` (a Postgres connection string, so data survives restarts). Don't set `DEBUG`.

## ✅ Tests

With `DEBUG=True` set:

```bash
python manage.py test tracker
```

# 💰 Uni Expense Tracker

A lightweight, secure web application built with Django to help university students and peers track their daily expenses, manage budgets, and monitor financial activity. 

🔗 **Live Demo:** [https://uni-expense-tracker.onrender.com](https://uni-expense-tracker.onrender.com)

---

## ✨ Features
* **User Authentication:** Secure login and session management powered by Django's built-in auth system.
* **Expense Management:** Add, view, and organize daily transactions and categories.
* **Budget Tracking:** Keep tabs on spending limits and financial goals.
* **Cloud Deployment:** Hosted live on Render with WhiteNoise handling static assets.

---

## 🛠️ Tech Stack
* **Backend:** Python, Django
* **Database:** SQLite (Development & Lightweight Production)
* **Styling:** HTML, CSS
* **Deployment:** Render (Free Tier), Gunicorn, WhiteNoise

---

## 🚀 Getting Started Locally

Follow these steps to run the project locally on your machine:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/fikirtedata/uni-expense-tracker.git](https://github.com/fikirtedata/uni-expense-tracker.git)
   cd uni-expense-tracker
   pip install -r requirements.txt
   export DEBUG=True        # Windows PowerShell: $env:DEBUG="True"
   python manage.py migrate
   python manage.py runserver
   ```

---

## ⚙️ Deploying on Render

* **Build command:** `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
* **Start command:** `gunicorn config.wsgi:application`
* **Environment variables:** `SECRET_KEY` (required), `DATABASE_URL` (optional, a hosted Postgres so data survives restarts). Do not set `DEBUG`.

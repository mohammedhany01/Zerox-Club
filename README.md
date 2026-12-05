# Zerox-Club

![Zerox-Club live site](https://github.com/user-attachments/assets/ae030f75-d5d4-4cd3-b054-3bef6fbb0a0b)

**Live demo:** https://zerox-club.vercel.app

A Django club management system for a sports club. It stores members, coaches, sports, subscriptions and bookings, and exposes read-only JSON endpoints for each. The repo also has a static landing page for the club in `Frontend/`.

## Stack

- Python, Django 6.1.1 (Django REST Framework 3.18.3 is listed in `requirements.txt`)
- SQLite database
- Static HTML and CSS for the landing page

## Data models (`core/models.py`)

- **Members**: name, age, phone, email, join date
- **Coaches**: name, age, phone, email, salary, sport
- **Sports**: name, description
- **Subscriptions**: member, start date, end date, price, active flag
- **Bookings**: member, coach, sport, date, time

## API endpoints

All are `GET` and return JSON lists:

| Endpoint | Returns |
| --- | --- |
| `/api/members/` | all members |
| `/api/coaches/` | all coaches |
| `/api/sports/` | all sports |
| `/api/subscriptions/` | all subscriptions |
| `/api/bookings/` | all bookings |

The Django admin is available at `/admin/`.

## Run locally

```bash
git clone https://github.com/mohammedhany01/Zerox-Club.git
cd Zerox-Club
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open `http://127.0.0.1:8000/admin/` to add data and `http://127.0.0.1:8000/api/members/` to see the JSON.

To view the landing page, open `Frontend/index.html` in a browser.

## Project structure

```
ClubSystem/   Django project settings and root URLs
core/         models, views and API URLs
Frontend/     landing page (index.html, club.css)
manage.py
requirements.txt
```

## Current limitations

- The API endpoints are read-only. Data is added through the Django admin.
- The landing page is static and is not connected to the API.

# AZ News

AZ News is a Django news website for publishing and browsing reporting from Nepal and around the world.

## Features

- Featured and latest news homepage
- Article detail pages with images and source credits
- Category browsing and story search
- Contact form with Django Admin management
- Responsive frontend with static CSS, JavaScript, and image assets

## Tech stack

- Python
- Django 6.1.3
- Pillow 13.0.0
- SQLite

## Setup

```bash
git clone https://github.com/<your-username>/<your-repository>.git
cd aznews
python -m venv env
```

Activate the environment.

Windows PowerShell:

```powershell
.\env\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source env/bin/activate
```

Install dependencies and prepare the database:

```bash
python -m pip install "Django==6.1.3" "Pillow==13.0.0"
python manage.py migrate
python manage.py createsuperuser
```

Start the website:

```bash
python manage.py runserver
```

Website: http://127.0.0.1:8000/  
Admin panel: http://127.0.0.1:8000/admin/

## Testing

```bash
python manage.py test
```

## Main routes

- `/` — Homepage
- `/latest-news/` — Latest stories and search
- `/category/` — News categories
- `/article/<slug>/` — Article details
- `/about/` — About page
- `/contact/` — Contact form
- `/admin/` — Admin panel

## Project structure

```text
aznews_project/   Django configuration
news/             News app, models, views, templates, and tests
static/           CSS, JavaScript, fonts, and frontend images
media/            Uploaded article images
manage.py         Django management commands
db.sqlite3        Local development database

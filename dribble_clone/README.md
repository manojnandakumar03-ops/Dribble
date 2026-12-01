# Dribbble Clone (Django)

A responsive Dribbble-inspired landing page built with Django.

## Run on Windows

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Optional admin account

```powershell
py manage.py createsuperuser
```

Then visit http://127.0.0.1:8000/admin/

## Customize
- Edit `dribble/templates/dribble/home.html` to change the page content.
- Edit `dribble/static/dribble/css/style.css` to change the design.
- Replace `YOUR NAME` and `YOUR REGISTER NUMBER` in the footer with your details.

The gallery uses remote Unsplash image URLs, so an internet connection is needed to load the sample thumbnails.

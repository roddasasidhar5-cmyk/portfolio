# Sasidhar Rodda: Animated Portfolio with a Built-in Editor (Django + SQLite)

## First-time setup
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py makemigrations portfolio
python manage.py migrate
python manage.py seed_data       # loads your resume content (never overwrites your edits)
python manage.py createsuperuser # this is your editor login
```

## Editing like a Word document
1. Double-click **Edit-Portfolio.bat** (Windows) or **edit-portfolio.command** (Mac/Linux).
   It starts the server and opens the login page. Put a shortcut to it on your desktop.
   On the public page you can also press **Ctrl+Shift+E** to reach the login page.
2. Sign in. The portfolio opens in editing mode.
3. Click any text and type. Use **+ Add** and **×** to add or remove projects, skills, education and certifications.
4. Press **Save changes** (or Ctrl+S). The public page shows the new content straight away.
5. **Preview** shows the page as visitors see it. **Messages** lists contact-form messages. **Log out** ends editing.

Only accounts with staff access can edit. Visitors never see the editing tools.

## Other settings
- Colours: CSS variables at the top of `portfolio/static/portfolio/css/style.css`
- `python manage.py seed_data --reset` erases your edits and reloads the resume defaults.
- Before deploying: change `SECRET_KEY`, set `DEBUG = False` and set `ALLOWED_HOSTS` in `portfolio_site/settings.py`.

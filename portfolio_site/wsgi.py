import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portfolio_site.settings")

# On Vercel the DB lives in /tmp and is wiped on cold starts.
# Run migrations + seed automatically so the site always has data.
if os.environ.get("VERCEL"):
    from django.core.management import call_command
    application = get_wsgi_application()
    try:
        call_command("migrate", "--run-syncdb", verbosity=0)
        call_command("seed_data", verbosity=0)
    except Exception:
        pass
else:
    application = get_wsgi_application()

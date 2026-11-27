import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "portfolio_site.settings")

# application must be a module-level name so Vercel's runtime can find it
application = get_wsgi_application()

# On Vercel the DB lives in /tmp and is wiped on cold starts.
# Run migrations + seed automatically so the site always has data.
if os.environ.get("VERCEL"):
    from django.core.management import call_command
    from django.contrib.auth import get_user_model
    try:
        call_command("migrate", "--run-syncdb", verbosity=0)
        call_command("seed_data", verbosity=0)
        
        # Create default admin if it doesn't exist
        User = get_user_model()
        if not User.objects.filter(username="admin").exists():
            User.objects.create_superuser(
                username="admin",
                email="admin@example.com",
                password="admin123"  # Change this in production!
            )
    except Exception:
        pass

# Vercel also accepts the name "app"
app = application

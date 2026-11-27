#!/bin/bash
# Double-click (Mac) or run (Linux): starts the server and opens the editor login page.
cd "$(dirname "$0")"
[ -d venv ] && source venv/bin/activate
(python3 manage.py runserver >/dev/null 2>&1 &)
sleep 3
open http://127.0.0.1:8000/login/ 2>/dev/null || xdg-open http://127.0.0.1:8000/login/

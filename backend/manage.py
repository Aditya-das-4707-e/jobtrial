#!/usr/bin/env python
import os
import sys

if __name__ == "__main__":
    # Local development convenience: `python manage.py runserver` works without
    # exporting DJANGO_DEBUG first. Deployed processes (WSGI/ASGI, Vercel) never
    # run this command, so production stays fail-closed: no DJANGO_DEBUG means
    # DEBUG=0 and a strong DJANGO_SECRET_KEY is required.
    # if sys.argv[1:2] == ["runserver"] and "DJANGO_DEBUG" not in os.environ:
     #   os.environ["DJANGO_DEBUG"] = "1"

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)

#!/usr/bin/env bash
# Start the Django backend (http://127.0.0.1:8000) and the Vite frontend
# (http://localhost:5173) together.
set -u

ROOT="$(cd "$(dirname "$0")" && pwd)"

# Backend: debug mode auto-generates a throwaway secret key.
(cd "$ROOT/backend" && DJANGO_DEBUG=1 venv/bin/python manage.py runserver 8000) > /tmp/jobtrail-backend.log 2>&1 &
BACK_PID=$!

# Frontend: Vite on port 5173, proxying /api to the backend on :8000.
(cd "$ROOT/frontend" && npm run dev) > /tmp/jobtrail-frontend.log 2>&1 &
FRONT_PID=$!

trap 'kill $BACK_PID $FRONT_PID 2>/dev/null' INT TERM

echo "Backend:  http://127.0.0.1:8000 (health: /api/health/)"
echo "Frontend: http://localhost:5173 (proxies /api to :8000)"
echo "Press Ctrl-C to stop."
wait

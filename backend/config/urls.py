from django.urls import include, path
from django.views.generic.base import RedirectView

from jobs import errors

urlpatterns = [
    # Visiting the root should show the backend is alive: redirect to the
    # health endpoint under /api/.
    path("", RedirectView.as_view(url="/api/health/")),
    path("api/", include("jobs.urls")),
]

handler400 = errors.bad_request
handler403 = errors.permission_denied
handler404 = errors.page_not_found
handler500 = errors.server_error

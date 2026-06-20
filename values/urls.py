## NOTE  lists the web addresses. "If someone visits this URL, run that function."

from django.urls import path
from . import views


# ─────────────────────────────────────────────────────────────
# THE PATHS / API ROUTES
# Each path() line wires a URL to a view function.
# ─────────────────────────────────────────────────────────────

urlpatterns = [
    path("entries/add", views.add_entry),     # POST here to save
    path("entries", views.list_entries),       # GET here to read ALL entries
    path("entries/<int:entry_id>/delete", views.delete_entry),  # DELETE here to delete
    path("entries/<int:entry_id>", views.retrieve_entry),  # GET here to read one entry
]

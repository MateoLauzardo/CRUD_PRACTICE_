## NOTE the functions that do the work. "Take the request, talk to the database, send something back."

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Entry



# ROUTE 1 — ADD a value to the database  (the "write" / Create) This whole function is one round trip: input -> DB -> response.
@csrf_exempt  # learning shortcut: lets us POST raw JSON without a token. NOT for production.
def add_entry(request):
    if request.method != "POST":
        return JsonResponse({"error": "use POST to add"}, status=405)

    # ── API: the INPUT (what the client sends in) ──
    data = json.loads(request.body)

    # ── implementation (hidden guts): write a new row to the DB ──
    entry = Entry.objects.create(name=data["name"], value=data["value"])

    # ── API: the OUTPUT (what the client gets back) ──
    return JsonResponse({"status": "saved", "id": entry.id})



# ROUTE 2 — RETRIEVE all values from the database  (the "read")
def list_entries(request):
    if request.method != "GET":
        return JsonResponse({"error": "use GET to read"}, status=405)

    # ── implementation: pull every row out of the DB ──
    entries = Entry.objects.all().values("id", "name", "value", "created_at")

    # ── API: the OUTPUT ──
    return JsonResponse({"entries": list(entries)})



# ROUTE 3 — DELETE a value from the database  (the "delete")
def delete_entry(request, entry_id):
    
    if request.method != "DELETE":
        return JsonResponse({"error": "use DELETE to delete"}, status=405)

    try:
        entry = Entry.objects.get(id=entry_id)
        entry.delete()
        return JsonResponse({"status": "deleted"})
    except Entry.DoesNotExist:
        return JsonResponse({"error": "entry not found"}, status=404)
    


# ROUTE 4 — RETRIEVE one value from the database  (the "read")
def retrieve_entry(request, entry_id):
    if request.method != "GET":
        return JsonResponse({"error": "use GET to read"}, status=405)

    try:
        entry = Entry.objects.get(id=entry_id)
        return JsonResponse({
            "id": entry.id,
            "name": entry.name,
            "value": entry.value,
            "created_at": entry.created_at
        })
    except Entry.DoesNotExist:
        return JsonResponse({"error": "entry not found"}, status=404)
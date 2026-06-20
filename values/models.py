## NOTE makes the database table. "Here's what I want to store."

from django.db import models


# ─────────────────────────────────────────────────────────────
# THE DATABASE
# This class IS a table. Each attribute below is a column.
# Django turns this Python class into a real SQLite table for you.
# One row in the table = one Entry object.
# ─────────────────────────────────────────────────────────────

#NOTE - These contain the methods 
class Entry(models.Model):
    name = models.CharField(max_length=100)        # a text column
    value = models.IntegerField()                  # a number column
    created_at = models.DateTimeField(auto_now_add=True)  # auto-filled timestamp
    id = models.AutoField(primary_key=True) # auto-incrementing ID column 

    def __str__(self):
        return f"{self.name} = {self.value}"

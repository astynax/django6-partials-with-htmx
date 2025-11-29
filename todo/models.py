from django.db import models


class TodoItem(models.Model):
    description = models.TextField()
    done = models.BooleanField(db_index=True, default = False)  # pyright:ignore
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

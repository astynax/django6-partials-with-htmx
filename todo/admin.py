from django.contrib import admin

from . import models


class TodoItemAdmin(admin.ModelAdmin):
    list_display = ('description',)


admin.site.register(models.TodoItem, TodoItemAdmin)

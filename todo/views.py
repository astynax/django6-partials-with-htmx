from django.db.transaction import atomic
from django.http import HttpResponseNotAllowed
from django.views.generic import ListView
from django.shortcuts import get_object_or_404, render

from . import models


class TodoList(ListView):
    model = models.TodoItem


@atomic
def todo_toggle(request, pk: int):
    if request.method != 'POST':
        return HttpResponseNotAllowed(["POST"])
    item = get_object_or_404(models.TodoItem, pk=pk)
    item.done = not item.done
    item.save()
    return render(request, 'todo/todoitem_list.html#item', {"item": item})

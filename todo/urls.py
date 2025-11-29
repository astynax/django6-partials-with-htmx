from django.urls import path

from . import views

urlpatterns = [
    path('', views.TodoList.as_view()),
    path('item/<int:pk>/toggle/', views.todo_toggle, name='todo_toggle'),
]

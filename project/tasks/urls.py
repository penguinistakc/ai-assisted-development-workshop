from django.urls import path

from . import views

urlpatterns = [
    path("", views.task_list, name="task-list"),
    path("<int:pk>/update/", views.task_update, name="task-update"),
    path("<int:pk>/toggle/", views.task_toggle, name="task-toggle"),
    path("<int:pk>/delete/", views.task_delete, name="task-delete"),
    path("clear/", views.task_clear_all, name="task-clear"),
]

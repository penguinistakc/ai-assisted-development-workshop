from django.shortcuts import get_object_or_404, redirect, render

from .forms import TaskForm
from .models import Task


def task_list(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("task-list")
    else:
        form = TaskForm()

    tasks = Task.objects.all()
    return render(request, "tasks/task_list.html", {"tasks": tasks, "form": form})


def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
    return redirect("task-list")


def task_toggle(request, pk):
    if request.method == "POST":
        task = get_object_or_404(Task, pk=pk)
        task.completed = not task.completed
        task.save(update_fields=["completed", "updated_at"])
    return redirect("task-list")


def task_delete(request, pk):
    if request.method == "POST":
        task = get_object_or_404(Task, pk=pk)
        task.delete()
    return redirect("task-list")


def task_clear_all(request):
    if request.method == "POST":
        Task.objects.all().delete()
    return redirect("task-list")

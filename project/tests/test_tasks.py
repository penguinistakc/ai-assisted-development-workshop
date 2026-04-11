import pytest
from django.urls import reverse

from tasks.models import Task


@pytest.mark.django_db
def test_task_model_creation():
    task = Task.objects.create(title="Buy groceries")
    assert task.pk is not None
    assert task.title == "Buy groceries"
    assert task.completed is False
    assert task.created_at is not None
    assert str(task) == "Buy groceries"


@pytest.mark.django_db
def test_task_list_view_get(client):
    url = reverse("task-list")
    response = client.get(url)
    assert response.status_code == 200
    assert b"Todo App" in response.content


@pytest.mark.django_db
def test_task_list_shows_all_tasks(client):
    Task.objects.create(title="Task one")
    Task.objects.create(title="Task two")
    url = reverse("task-list")
    response = client.get(url)
    assert b"Task one" in response.content
    assert b"Task two" in response.content


@pytest.mark.django_db
def test_create_task_post(client):
    url = reverse("task-list")
    response = client.post(url, {"title": "New task"})
    assert response.status_code == 302
    assert Task.objects.filter(title="New task").exists()


@pytest.mark.django_db
def test_create_task_empty_title_rejected(client):
    url = reverse("task-list")
    response = client.post(url, {"title": ""})
    assert response.status_code == 200
    assert Task.objects.count() == 0


@pytest.mark.django_db
def test_update_task(client, task):
    url = reverse("task-update", args=[task.pk])
    response = client.post(url, {"title": "Updated title"})
    assert response.status_code == 302
    task.refresh_from_db()
    assert task.title == "Updated title"


@pytest.mark.django_db
def test_toggle_task_completion(client, task):
    assert task.completed is False
    url = reverse("task-toggle", args=[task.pk])
    client.post(url)
    task.refresh_from_db()
    assert task.completed is True
    client.post(url)
    task.refresh_from_db()
    assert task.completed is False


@pytest.mark.django_db
def test_delete_task(client, task):
    url = reverse("task-delete", args=[task.pk])
    response = client.post(url)
    assert response.status_code == 302
    assert not Task.objects.filter(pk=task.pk).exists()


@pytest.mark.django_db
def test_clear_all_tasks(client):
    Task.objects.create(title="Task A")
    Task.objects.create(title="Task B")
    url = reverse("task-clear")
    response = client.post(url)
    assert response.status_code == 302
    assert Task.objects.count() == 0

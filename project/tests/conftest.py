import pytest


@pytest.fixture
def task(db):
    from tasks.models import Task

    return Task.objects.create(title="Test task")

import pytest
from models.user import User
from models.project import Project
from models.task import Task


def test_user_creation():
    user = User("Alex", "alex@email.com")
    assert user.name == "Alex"
    assert user.email == "alex@email.com"
    assert user.projects == []


def test_add_project():
    user = User("Alex", "alex@email.com")
    project = Project("CLI Tool")

    user.add_project(project)

    assert len(user.projects) == 1
    assert user.projects[0].title == "CLI Tool"


def test_task_completion():
    task = Task("Implement feature")
    assert task.status == "pending"

    task.mark_complete()
    assert task.status == "completed"
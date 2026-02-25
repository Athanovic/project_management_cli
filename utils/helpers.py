def find_user(users, name):
    """Return user by name."""
    return next((u for u in users if u.name == name), None)


def find_project(user, title):
    """Return project by title."""
    return next((p for p in user.projects if p.title == title), None)


def find_task(project, title):
    """Return task by title."""
    return next((t for t in project.tasks if t.title == title), None)
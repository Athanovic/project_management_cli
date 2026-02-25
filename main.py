import argparse
from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import save_data, load_data
from utils.helpers import find_user

# Load existing data
data = load_data()
users = []


def rebuild_data():
    """Rebuild User, Project, Task objects from JSON."""
    global users

    users.clear()

    for u in data.get("users", []):
        user = User(u["name"], u["email"])
        user.id = u["id"]

        for p in u.get("projects", []):
            project = Project(p["title"], p["description"], p["due_date"])
            project.id = p["id"]

            for t in p.get("tasks", []):
                task = Task(t["title"], t["assigned_to"])
                task.id = t["id"]
                task.status = t["status"]
                project.add_task(task)

            user.add_project(project)

        users.append(user)


def save_all():
    """Save entire users list to JSON."""
    save_data({"users": [u.to_dict() for u in users]})


def add_user(args):
    user = User(args.name, args.email)
    users.append(user)
    save_all()
    print(f"User {user.name} added.")


def list_users(args):
    if not users:
        print("No users found.")
        return

    for user in users:
        print(user)


def main():
    rebuild_data()  # 🔥 important

    parser = argparse.ArgumentParser(description="Project Management CLI")
    subparsers = parser.add_subparsers(dest="command")

    # Add User
    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    # List Users
    list_parser = subparsers.add_parser("list-users")
    list_parser.set_defaults(func=list_users)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
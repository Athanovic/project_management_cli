# Python Project Management CLI Tool

## Overview
This is a command-line project management system built using Python.
It allows administrators to manage users, projects, and tasks with persistent storage.

---

## Feature
- Add and list users
- Add projects to users
- Assign tasks to projects
- Mark tasks as complete
- JSON file persistence
- Modular OOP design
- Unit testing with pytest
- CLI built with argparse

---

## Project Structure
main.py
models/
utils/
data/
tests/
requirements.txt

---

## Installation
git clone <your-repo-url>
cd project_management_cli
pip install -r requirements.txt

---

## Running the CLI
- Show Help:
python main.py --help
- Add User:
python main.py add-user --name "Alex" --email "alex@email.com"
- Running Tests:
pytest

---

## Technologies Used
Python 3.10+
argparse
json
pytest
rich (optional)

---

## Author
Athanas Mochama
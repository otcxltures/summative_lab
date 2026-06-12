# CLI Project Tracker

Simple command-line project management tool for managing users, projects, and tasks.

Setup
- Create a virtualenv and install requirements:

```
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Usage
- Add user:

```
python main.py add-user --name "Alex" --email alex@example.com
```

- Add project for user:

```
python main.py add-project --user "Alex" --title "CLI Tool" --description "Build a CLI"
```

- Add task to project:

```
python main.py add-task --project "CLI Tool" --title "Implement add-task" --assigned-to "Alex"
```

- List projects for a user:

```
python main.py list-projects --user "Alex"
```

Data persistence
- Data is saved in `data/data.json` (JSON).

Testing
- Run unit tests with:

```
python -m unittest discover -v
```

Known issues
- Very small sample project: improvements possible (validation, concurrency, richer CLI UX).

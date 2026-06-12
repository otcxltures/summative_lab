#!/usr/bin/env python3
import argparse
from utils.storage import Storage
from utils.helpers import pretty_print


def add_user(args, store: Storage):
    user = store.add_user({"name": args.name, "email": args.email})
    print(f"Added user: {user['name']} (id={user['id']})")


def list_users(args, store: Storage):
    users = store.get_users()
    pretty_print(users, title="Users")


def add_project(args, store: Storage):
    user = store.find_user_by_name(args.user)
    if not user:
        print(f"User '{args.user}' not found")
        return
    project = {
        "title": args.title,
        "description": args.description or "",
        "due_date": args.due_date or "",
        "owner_id": user["id"],
        "tasks": [],
        "id": None,
    }
    proj = store.add_project(project)
    print(f"Added project: {proj['title']} (id={proj['id']})")


def list_projects(args, store: Storage):
    if args.user:
        user = store.find_user_by_name(args.user)
        if not user:
            print(f"User '{args.user}' not found")
            return
        projects = [p for p in store.get_projects() if p.get('owner_id') == user['id']]
        pretty_print(projects, title=f"Projects for {user['name']}")
    else:
        pretty_print(store.get_projects(), title="Projects")


def add_task(args, store: Storage):
    project = store.find_project_by_title(args.project)
    if not project:
        print(f"Project '{args.project}' not found")
        return
    user = None
    if args.assigned_to:
        user = store.find_user_by_name(args.assigned_to)
        if not user:
            print(f"Assignee '{args.assigned_to}' not found")
            return
    task = {
        "title": args.title,
        "status": "todo",
        "assigned_to": user['id'] if user else None,
        "project_id": project['id'],
        "id": None,
    }
    t = store.add_task(task)
    print(f"Added task: {t['title']} (id={t['id']}) to project {project['title']}")


def list_tasks(args, store: Storage):
    project = None
    if args.project:
        project = store.find_project_by_title(args.project)
        if not project:
            print(f"Project '{args.project}' not found")
            return
        tasks = [t for t in store.get_tasks() if t.get('project_id') == project['id']]
        pretty_print(tasks, title=f"Tasks for project {project['title']}")
    else:
        pretty_print(store.get_tasks(), title="Tasks")


def complete_task(args, store: Storage):
    task = store.find_task_by_id(int(args.id))
    if not task:
        print(f"Task id {args.id} not found")
        return
    task['status'] = 'done'
    store.update_task(task)
    print(f"Marked task {task['id']} as done")


def search_projects(args, store: Storage):
    user = store.find_user_by_name(args.user)
    if not user:
        print(f"User '{args.user}' not found")
        return
    projects = [p for p in store.get_projects() if p.get('owner_id') == user['id']]
    pretty_print(projects, title=f"Projects for {user['name']}")


def build_parser():
    parser = argparse.ArgumentParser(description="CLI Project Management Tool")
    parser.add_argument('--data', help='Path to data file', default='data/data.json')
    sub = parser.add_subparsers(dest='cmd')

    p = sub.add_parser('add-user')
    p.add_argument('--name', required=True)
    p.add_argument('--email', required=True)

    p = sub.add_parser('list-users')

    p = sub.add_parser('add-project')
    p.add_argument('--user', required=True)
    p.add_argument('--title', required=True)
    p.add_argument('--description')
    p.add_argument('--due-date', dest='due_date')

    p = sub.add_parser('list-projects')
    p.add_argument('--user')

    p = sub.add_parser('add-task')
    p.add_argument('--project', required=True)
    p.add_argument('--title', required=True)
    p.add_argument('--assigned-to')

    p = sub.add_parser('list-tasks')
    p.add_argument('--project')

    p = sub.add_parser('complete-task')
    p.add_argument('--id', required=True)

    p = sub.add_parser('search-projects')
    p.add_argument('--user', required=True)

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    store = Storage(path=args.data)
    store.load()

    if args.cmd == 'add-user':
        add_user(args, store)
    elif args.cmd == 'list-users':
        list_users(args, store)
    elif args.cmd == 'add-project':
        add_project(args, store)
    elif args.cmd == 'list-projects':
        list_projects(args, store)
    elif args.cmd == 'add-task':
        add_task(args, store)
    elif args.cmd == 'list-tasks':
        list_tasks(args, store)
    elif args.cmd == 'complete-task':
        complete_task(args, store)
    elif args.cmd == 'search-projects':
        search_projects(args, store)
    else:
        parser.print_help()

    store.save()


if __name__ == '__main__':
    main()

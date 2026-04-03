from __future__ import annotations

import argparse
from pathlib import Path
from typing import List

from .models import Todo
from .storage import JsonStore


def _next_id(todos: List[Todo]) -> int:
    if not todos:
        return 1
    return max(t.id for t in todos) + 1


def _find_by_id(todos: List[Todo], todo_id: int) -> Todo | None:
    for todo in todos:
        if todo.id == todo_id:
            return todo
    return None


def _format(todo: Todo) -> str:
    status = "x" if todo.done else " "
    return f"[{status}] {todo.id}: {todo.title} (created {todo.created_at})"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="Simple Todo CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    add_p = sub.add_parser("add", help="Add a new todo")
    add_p.add_argument("title", nargs="+", help="Todo text")

    list_p = sub.add_parser("list", help="List todos")
    list_p.add_argument("--all", action="store_true", help="Show done items too")

    done_p = sub.add_parser("done", help="Mark a todo as done")
    done_p.add_argument("id", type=int, help="Todo id")

    delete_p = sub.add_parser("delete", help="Delete a todo")
    delete_p.add_argument("id", type=int, help="Todo id")

    clear_p = sub.add_parser("clear", help="Clear all todos")

    edit_p = sub.add_parser("edit", help="Edit a todo")
    edit_p.add_argument("id", type=int, help="Todo id")
    edit_p.add_argument("title", nargs="+", help="New text")

    return parser


def run(argv: List[str]) -> int:
    data_path = Path(__file__).resolve().parents[1] / "data" / "todos.json"
    store = JsonStore(data_path)
    todos = store.load()

    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "add":
        title = " ".join(args.title).strip()
        if not title:
            print("Title cannot be empty")
            return 1
        todo = Todo.new(_next_id(todos), title)
        todos.append(todo)
        store.save(todos)
        print(f"Added: {_format(todo)}")
        return 0

    if args.command == "list":
        items = todos if args.all else [t for t in todos if not t.done]
        if not items:
            print("No todos")
            return 0
        for item in items:
            print(_format(item))
        return 0

    if args.command == "done":
        todo = _find_by_id(todos, args.id)
        if not todo:
            print(f"Todo id {args.id} not found")
            return 1
        todo.done = True
        store.save(todos)
        print(f"Done: {_format(todo)}")
        return 0

    if args.command == "delete":
        todo = _find_by_id(todos, args.id)
        if not todo:
            print(f"Todo id {args.id} not found")
            return 1
        todos = [t for t in todos if t.id != args.id]
        store.save(todos)
        print(f"Deleted: {args.id}")
        return 0

    if args.command == "clear":
        store.save([])
        print("Cleared all todos")
        return 0

    if args.command == "edit":
        todo = _find_by_id(todos, args.id)
        if not todo:
            print(f"Todo id {args.id} not found")
            return 1
        title = " ".join(args.title).strip()
        if not title:
            print("Title cannot be empty")
            return 1
        todo.title = title
        store.save(todos)
        print(f"Updated: {_format(todo)}")
        return 0

    return 1

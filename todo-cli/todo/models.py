from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Any, Dict


@dataclass
class Todo:
    id: int
    title: str
    done: bool
    created_at: str

    @staticmethod
    def new(todo_id: int, title: str) -> "Todo":
        return Todo(
            id=todo_id,
            title=title,
            done=False,
            created_at=datetime.utcnow().isoformat(timespec="seconds") + "Z",
        )

    @staticmethod
    def from_dict(data: Dict[str, Any]) -> "Todo":
        return Todo(
            id=int(data["id"]),
            title=str(data["title"]),
            done=bool(data.get("done", False)),
            created_at=str(data.get("created_at", "")),
        )

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "done": self.done,
            "created_at": self.created_at,
        }

from __future__ import annotations

import json
from pathlib import Path
from typing import List

from .models import Todo


class JsonStore:
    def __init__(self, file_path: Path) -> None:
        self.file_path = file_path
        self.file_path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> List[Todo]:
        if not self.file_path.exists():
            return []
        raw = self.file_path.read_text(encoding="utf-8").strip()
        if not raw:
            return []
        data = json.loads(raw)
        if not isinstance(data, list):
            return []
        return [Todo.from_dict(item) for item in data]

    def save(self, todos: List[Todo]) -> None:
        data = [todo.to_dict() for todo in todos]
        self.file_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

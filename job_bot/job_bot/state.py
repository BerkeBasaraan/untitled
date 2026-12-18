"""Daha önce gönderilen ilanları hatırlar; aynı ilan iki kez gelmez."""

import json
from pathlib import Path

MAX_IDS = 5000


class SeenStore:
    def __init__(self, path: Path):
        self.path = path
        self.ids: list[str] = []
        if path.exists():
            try:
                self.ids = json.loads(path.read_text())
            except (json.JSONDecodeError, OSError):
                self.ids = []
        self._set = set(self.ids)

    def __contains__(self, job_id: str) -> bool:
        return job_id in self._set

    def add(self, job_id: str) -> None:
        if job_id not in self._set:
            self.ids.append(job_id)
            self._set.add(job_id)

    def save(self) -> None:
        self.ids = self.ids[-MAX_IDS:]
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(json.dumps(self.ids))

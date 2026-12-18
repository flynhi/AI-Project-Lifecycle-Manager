"""Minimal in-memory task tracker used as a skill evaluation fixture."""

from dataclasses import dataclass, field


@dataclass
class Task:
    title: str
    completed: bool = False


@dataclass
class TaskTracker:
    tasks: list[Task] = field(default_factory=list)

    def add(self, title: str) -> Task:
        normalized = title.strip()
        if not normalized:
            raise ValueError("Task title cannot be empty")
        task = Task(title=normalized)
        self.tasks.append(task)
        return task

    def list_tasks(self) -> list[Task]:
        return list(self.tasks)

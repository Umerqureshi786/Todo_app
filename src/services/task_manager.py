from typing import List, Optional
from src.domain.task import Task

class TaskManager:
    def __init__(self):
        self._tasks: List[Task] = []
        self._id_counter: int = 1

    def _generate_id(self) -> int:
        new_id = self._id_counter
        self._id_counter += 1
        return new_id

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        if not title:
            raise ValueError("Title cannot be empty")
        
        task_id = self._generate_id()
        task = Task(id=task_id, title=title, description=description)
        self._tasks.append(task)
        return task

    def get_all_tasks(self) -> List[Task]:
        return self._tasks

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                if title is not None:
                    if not title:
                         raise ValueError("Title cannot be empty")
                    task.title = title
                if description is not None:
                    task.description = description
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def toggle_complete(self, task_id: int) -> Task:
        for task in self._tasks:
            if task.id == task_id:
                task.completed = not task.completed
                return task
        raise ValueError(f"Task with ID {task_id} not found")

    def delete_task(self, task_id: int) -> bool:
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                del self._tasks[i]
                return True
        raise ValueError(f"Task with ID {task_id} not found")

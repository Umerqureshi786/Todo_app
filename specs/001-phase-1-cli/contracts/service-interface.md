# Service Interface Contract: TaskManager

This contract defines the public API of the `TaskManager` service class. The CLI must strictly adhere to this interface.

## Methods

### `add_task`

Creates a new task.

- **Input**:
  - `title` (str): Required. Non-empty.
  - `description` (str, optional): Defaults to None.
- **Output**:
  - `Task`: The created task object.
- **Errors**:
  - `ValueError`: If title is empty.

### `get_all_tasks`

Retrieves all tasks.

- **Input**: None
- **Output**:
  - `List[Task]`: List of all task objects.

### `update_task`

Updates an existing task.

- **Input**:
  - `task_id` (int): ID of task to update.
  - `title` (str, optional): New title.
  - `description` (str, optional): New description.
- **Output**:
  - `Task`: The updated task object.
- **Errors**:
  - `ValueError`: If task_id does not exist.

### `delete_task`

Removes a task.

- **Input**:
  - `task_id` (int): ID of task to delete.
- **Output**:
  - `bool`: True if deleted, raises error if not found.
- **Errors**:
  - `ValueError`: If task_id does not exist.

### `toggle_complete`

Toggles the completion status of a task.

- **Input**:
  - `task_id` (int): ID of task to toggle.
- **Output**:
  - `Task`: The updated task object with new status.
- **Errors**:
  - `ValueError`: If task_id does not exist.

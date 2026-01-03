# Data Model: Phase 1 CLI

## Entities

### Task

The core entity representing a unit of work.

| Field | Type | Required | Default | Mutable | Description |
|-------|------|----------|---------|---------|-------------|
| `id` | `int` | Yes | Auto-inc | No | Unique identifier |
| `title` | `str` | Yes | - | Yes | Task summary (Cannot be empty) |
| `description` | `str` | No | `None` | Yes | Detailed explanation |
| `completed` | `bool` | Yes | `False` | Yes | Completion status |

## Persistence

**Storage Mechanism**: In-Memory List
**Implementation**: `List[Task]` inside `TaskManager`.
**Volatility**: All data is lost when the application process terminates.

## Validation Rules

1. **ID Uniqueness**: Handled by the generic auto-increment counter in `TaskManager`.
2. **Title**: Must be a non-empty string.
3. **Description**: Can be empty string or None.
4. **State**: `completed` starts as `False`.

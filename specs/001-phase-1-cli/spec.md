# Feature Specification: Phase 1 CLI

**Feature Branch**: `001-phase-1-cli`
**Created**: 2026-01-03
**Status**: Draft
**Input**: User description: "Specification Prompt For hackathon II Phase 1..."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add a Task (Priority: P1)

As a user, I want to add a new task with a title and optional description so that I can track what I need to do.

**Why this priority**: Essential for populating the todo list; without tasks, the system has no value.

**Independent Test**: Start the app, select "Add task", enter valid details, and verify the task appears in the list (or is returned as created).

**Acceptance Scenarios**:

1. **Given** the application is running, **When** I choose "Add task" and enter "Buy milk", **Then** a new task with title "Buy milk" and unique ID is created.
2. **Given** I am adding a task, **When** I leave the title empty, **Then** the system rejects the input and shows an error.
3. **Given** I am adding a task, **When** I provide a description, **Then** the stored task includes the description.

---

### User Story 2 - View All Tasks (Priority: P1)

As a user, I want to see a list of all my tasks so that I know what is pending and what is done.

**Why this priority**: Core visibility feature; allows users to review their data.

**Independent Test**: Add multiple tasks, then select "View all tasks" and verify all added tasks are displayed with correct details.

**Acceptance Scenarios**:

1. **Given** tasks exist in memory, **When** I choose "View all tasks", **Then** all tasks are displayed with ID, title, and completion status.
2. **Given** a task is completed, **When** I view the list, **Then** the task clearly indicates it is completed (e.g., [x] vs [ ]).

---

### User Story 3 - Update a Task (Priority: P2)

As a user, I want to correct the title or description of a task so that my list remains accurate.

**Why this priority**: allows users to fix mistakes or add details later.

**Independent Test**: Create a task, update its title, then view the task list to confirm the change.

**Acceptance Scenarios**:

1. **Given** a task exists with ID 1, **When** I choose "Update task" for ID 1 and enter a new title, **Then** the task's title is updated.
2. **Given** I update a task, **When** I only provide a description and leave title blank (skip), **Then** only the description is updated.
3. **Given** I try to update a non-existent ID, **Then** an error "Task not found" is displayed.

---

### User Story 4 - Mark Task Complete/Incomplete (Priority: P2)

As a user, I want to toggle a task's status so that I can track my progress.

**Why this priority**: Fundamental todo functionality to track work completion.

**Independent Test**: Create a task, mark it complete, verify status in list. Mark it incomplete, verify status again.

**Acceptance Scenarios**:

1. **Given** a pending task, **When** I mark it complete, **Then** its status changes to true.
2. **Given** a completed task, **When** I mark it incomplete, **Then** its status changes to false.
3. **Given** a non-existent ID, **When** I try to mark it, **Then** an error is shown.

---

### User Story 5 - Delete a Task (Priority: P3)

As a user, I want to remove tasks I no longer need so that my list stays uncluttered.

**Why this priority**: Housekeeping feature; important but system works without it initially.

**Independent Test**: Create a task, delete it, then view the list to confirm it is gone.

**Acceptance Scenarios**:

1. **Given** a task exists, **When** I delete it by ID, **Then** it is removed from memory and no longer appears in the list.
2. **Given** a non-existent ID, **When** I try to delete it, **Then** an error "Task not found" is displayed.

### Edge Cases

- **Invalid ID Format**: Inputting non-numeric IDs should be handled gracefully (no crash).
- **Empty Description**: Adding/updating with empty description is valid (optional field).
- **Concurrency**: (Not applicable for single-user CLI Phase 1).

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST allow creating a new task with a required title and optional description.
- **FR-002**: System MUST assign a unique auto-incremented integer ID to every new task.
- **FR-003**: System MUST store all tasks in memory (RAM) only; no persistence.
- **FR-004**: System MUST list all tasks showing ID, title, and completion status.
- **FR-005**: System MUST allow updating a task's title or description by its ID.
- **FR-006**: System MUST allow deleting a task by its ID.
- **FR-007**: System MUST allow toggling the completion status (true/false) of a task by ID.
- **FR-008**: System MUST run entirely in a terminal/console environment.
- **FR-009**: System MUST NOT crash on invalid input (e.g., empty title, invalid ID); specific error messages must be shown.
- **FR-010**: CLI layer MUST NOT contain business logic; it must delegate to a Service layer.

### Key Entities

- **Task**:
  - `id` (Integer, Unique, Auto-increment)
  - `title` (String, Required)
  - `description` (String, Optional)
  - `completed` (Boolean, Default: False)

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A user can perform the full lifecycle (Create -> View -> Update -> Complete -> Delete) of a task in the terminal without errors.
- **SC-002**: The application handles 100% of defined invalid inputs (empty title, missing ID) with user-friendly error messages instead of crashes.
- **SC-003**: The application starts and displays the main menu in under 1 second.
- **SC-004**: All Task operations modify the in-memory state correctly as verified by a subsequent "View" action.
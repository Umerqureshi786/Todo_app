---

description: "Implementation tasks for Phase 1 CLI"
---

# Tasks: Phase 1 CLI

**Input**: Design documents from `/specs/001-phase-1-cli/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Unit and Integration tests using pytest (Standard for Python)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Domain**: `src/domain/`
- **Services**: `src/services/`
- **CLI**: `src/cli/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure (src/domain, src/services, src/cli, tests/unit, tests/integration)
- [x] T002 Initialize main entry point in src/main.py (empty skeleton)
- [x] T003 Create empty `__init__.py` files in all src subdirectories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core domain and service infrastructure

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create Task entity class in src/domain/task.py (fields: id, title, description, completed)
- [x] T005 Create TaskManager service skeleton in src/services/task_manager.py
- [x] T006 Implement in-memory storage list in TaskManager
- [x] T007 Implement auto-increment ID generator in TaskManager

**Checkpoint**: Foundation ready - domain model and empty service container exist.

---

## Phase 3: User Story 1 - Add a Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to create new tasks

**Independent Test**: Call `add_task`, verify task is in list.

### Tests for User Story 1 (Recommended)

- [x] T008 [P] [US1] Create unit test for add_task in tests/unit/test_task_manager.py
- [x] T009 [P] [US1] Create integration test for CLI add flow in tests/integration/test_cli_add.py

### Implementation for User Story 1

- [x] T010 [US1] Implement add_task method in src/services/task_manager.py (validate title)
- [x] T011 [US1] Implement CLI menu loop skeleton in src/cli/app.py
- [x] T012 [US1] Implement "Add Task" menu option handling in src/cli/app.py
- [x] T013 [US1] Wire main.py to start CLI app

**Checkpoint**: Application runs, menu works, can add tasks (but not view them yet).

---

## Phase 4: User Story 2 - View All Tasks (Priority: P1)

**Goal**: specific capability to list tasks

**Independent Test**: Add tasks, call `get_all_tasks`, verify list matches.

### Tests for User Story 2

- [x] T014 [P] [US2] Create unit test for get_all_tasks in tests/unit/test_task_manager.py
- [x] T015 [P] [US2] Create integration test for CLI view flow in tests/integration/test_cli_view.py

### Implementation for User Story 2

- [x] T016 [US2] Implement get_all_tasks method in src/services/task_manager.py
- [x] T017 [US2] Implement "View Tasks" menu option handling in src/cli/app.py (formatted output)

**Checkpoint**: Can now Add AND View tasks. Basic MVP loop complete.

---

## Phase 5: User Story 3 - Update a Task (Priority: P2)

**Goal**: Allow modification of task details

**Independent Test**: Update a task, verify changes persist.

### Tests for User Story 3

- [x] T018 [P] [US3] Create unit test for update_task in tests/unit/test_task_manager.py
- [x] T019 [P] [US3] Create integration test for CLI update flow in tests/integration/test_cli_update.py

### Implementation for User Story 3

- [x] T020 [US3] Implement update_task method in src/services/task_manager.py (handle partial updates)
- [x] T021 [US3] Implement "Update Task" menu option handling in src/cli/app.py

**Checkpoint**: Task editing functional.

---

## Phase 6: User Story 4 - Mark Task Complete/Incomplete (Priority: P2)

**Goal**: Toggle completion status

**Independent Test**: Toggle status, verify change.

### Tests for User Story 4

- [x] T022 [P] [US4] Create unit test for toggle_complete in tests/unit/test_task_manager.py
- [x] T023 [P] [US4] Create integration test for CLI completion flow in tests/integration/test_cli_complete.py

### Implementation for User Story 4

- [x] T024 [US4] Implement toggle_complete method in src/services/task_manager.py
- [x] T025 [US4] Implement "Mark Complete/Incomplete" menu option handling in src/cli/app.py

**Checkpoint**: Task status management functional.

---

## Phase 7: User Story 5 - Delete a Task (Priority: P3)

**Goal**: Remove tasks

**Independent Test**: Delete task, verify it is gone.

### Tests for User Story 5

- [x] T026 [P] [US5] Create unit test for delete_task in tests/unit/test_task_manager.py
- [x] T027 [P] [US5] Create integration test for CLI delete flow in tests/integration/test_cli_delete.py

### Implementation for User Story 5

- [x] T028 [US5] Implement delete_task method in src/services/task_manager.py
- [x] T029 [US5] Implement "Delete Task" menu option handling in src/cli/app.py

**Checkpoint**: Full CRUD lifecycle complete.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final verification and cleanup

- [x] T030 Verify error handling for invalid inputs across all CLI actions
- [x] T031 Run full test suite (pytest) and ensure all tests pass
- [x] T032 Verify no global state/variables outside TaskManager instance
- [x] T033 Verify Architecture Law (CLI never touches Task objects directly, only calls Manager)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies.
- **Foundational (Phase 2)**: Depends on Phase 1. Blocks all stories.
- **User Stories (Phase 3-7)**: Depend on Foundational.
  - US1 (Add) and US2 (View) are effectively coupled for manual testing (need to add to view, view to verify add). Recommended to do US1 then US2 immediately.
  - US3, US4, US5 can be done in parallel after US1/US2.
- **Polish (Phase 8)**: Depends on all user stories.

### Parallel Opportunities

- Within each story phase, Unit Tests [P] and Integration Tests [P] can be written in parallel.
- US3, US4, US5 are independent of each other and can be parallelized.

---

## Implementation Strategy

### MVP First (US1 + US2)

1. Complete Setup & Foundational.
2. Implement Add Task (US1).
3. Implement View Tasks (US2).
4. **STOP and VALIDATE**: Can I add a task and see it? If yes, MVP achieved.

### Incremental Delivery

1. MVP (Add/View)
2. Add Update (US3)
3. Add Toggle (US4)
4. Add Delete (US5)
5. Polish

### Parallel Team Strategy

- Dev 1: US3 (Update)
- Dev 2: US4 (Toggle)
- Dev 3: US5 (Delete)
(All start after US1/US2 complete)

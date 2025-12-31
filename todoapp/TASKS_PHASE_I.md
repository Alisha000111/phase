# Phase I Tasks: In-Memory CLI MVP

This document breaks down the implementation of Phase I into sequential, atomic tasks based on `PLAN_PHASE_I.md` and `SPECS_PHASE_I.md`.

## [TASK-1] Initialize Project and Data Model
- **Description**: Setup the main application file and define the Task data structure/state.
- **Preconditions**: Approved Plan and Specification.
- **Action**: Create `todo.py`. Define a `tasks` list and `next_id` variable.
- **Reference**: Plan Section 3, Specs Section 3.
- **Artifacts**: `todo.py`.
- **Expected Output**: A Python file with initial collection state.

## [TASK-2] Implement CLI Menu and Exit Flow
- **Description**: Create the main application loop and basic menu display.
- **Preconditions**: [TASK-1].
- **Action**: Implement `while` loop, `show_menu()` function, and Option 6 (Exit).
- **Reference**: Plan Section 5, Specs Section 5.
- **Artifacts**: `todo.py`.
- **Expected Output**: App runs, displays menu, and exits gracefully on '6'.

## [TASK-3] Implement 'Add Task' Core Logic and UI
- **Description**: Add functionality to create and store tasks.
- **Preconditions**: [TASK-1], [TASK-2].
- **Action**: Create `add_task(title, description)` logic and UI handler for Option 1. Implement mandatory title check.
- **Reference**: Plan Section 4, Specs Section 4 (US1).
- **Artifacts**: `todo.py`.
- **Expected Output**: User can enter title/desc; task is added with auto-incremented ID.

## [TASK-4] Implement 'View Task List'
- **Description**: Display all stored tasks.
- **Preconditions**: [TASK-3].
- **Action**: Create `view_tasks()` to iterate over the `tasks` list. Handle empty list case ("Your task list is empty").
- **Reference**: Plan Section 5, Specs Section 6.
- **Artifacts**: `todo.py`.
- **Expected Output**: Option 2 prints all tasks in a readable format.

## [TASK-5] Implement 'Toggle Task Status'
- **Description**: Mark a task as complete or incomplete.
- **Preconditions**: [TASK-4].
- **Action**: Create logic to find task by ID and flip `is_completed`. Implement handler for Option 5.
- **Reference**: Plan Section 5, Specs Section 4 (US5).
- **Artifacts**: `todo.py`.
- **Expected Output**: Task status changes from incomplete to complete (and vice versa).

## [TASK-6] Implement 'Update Task'
- **Description**: Edit title or description of an existing task.
- **Preconditions**: [TASK-4].
- **Action**: Create `update_task(id, title, description)` logic and UI handler for Option 3.
- **Reference**: Plan Section 4, Specs Section 4 (US3).
- **Artifacts**: `todo.py`.
- **Expected Output**: Task details are modified for the specified ID.

## [TASK-7] Implement 'Delete Task'
- **Description**: Remove a task from memory.
- **Preconditions**: [TASK-4].
- **Action**: Create `delete_task(id)` logic and UI handler for Option 4.
- **Reference**: Plan Section 5, Specs Section 4 (US4).
- **Artifacts**: `todo.py`.
- **Expected Output**: Specified task is removed from the `tasks` list.

## [TASK-8] Finalize Error Handling and Validation
- **Description**: Robust input parsing and missing ID handling.
- **Preconditions**: [TASK-5] through [TASK-7].
- **Action**: Ensure all `input()` that expects IDs uses `try-except` for integers. Ensure "Task with ID [ID] not found" is displayed for missing items.
- **Reference**: Plan Section 6, Specs Section 7.
- **Artifacts**: `todo.py`.
- **Expected Output**: No crashes on invalid input; clear error messages for missing IDs.

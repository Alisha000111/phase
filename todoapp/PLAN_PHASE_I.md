# Phase I Implementation Plan: In-Memory CLI MVP

## 1. Introduction
This plan outlines the technical implementation for the Phase I "Evolution of Todo" application. The implementation will be a single-file Python script focusing on in-memory operations and a console-based UI.

## 2. Application Structure
The application will be contained in a single main script. It will use a procedural approach with clearly defined functions or a simple class to separate data management from the user interface.

- **Main Loop**: A `while` loop that displays the menu, accepts user input, and dispatches commands.
- **Data Storage**: A Python `list` of task objects (dictionaries) or `Task` class instances.

## 3. Data Design
### Task Data Structure
A dictionary or simple class instance representing a task:
```python
{
    "id": int,
    "title": str,
    "description": str,
    "is_completed": bool
}
```

### State Management
- `tasks`: A list `[]` to host the task objects.
- `next_id`: An integer counter starting at 1, incremented every time a new task is added to ensure unique IDs across the session.

## 4. Separation of Concerns
To ensure a clean architecture, the code will be organized into logical sections:

- **Data Operations**: Functions like `add_task()`, `delete_task()`, `find_task_by_id()`, and `update_task()`. These do not interact with `input()` or `print()`.
- **UI/CLI Handlers**: Functions like `show_menu()`, `handle_add_task_input()`, and `display_tasks_table()`. These handle user interaction and output formatting.
- **Main Driver**: The entry point that orchestrates the workflow.

## 5. Interaction Flow Details
1. **Startup**: Initialize empty `tasks` list and `next_id = 1`.
2. **Menu Loop**:
   - `print()` formatted menu.
   - `input()` to get user choice.
   - Validate choice is a number between 1 and 6.
   - Execute corresponding handler.
3. **Task Manipulation**:
   - **Add**: Prompt for title (mandatory check) and description (optional).
   - **View**: Iterate through `tasks` list and print formatted output.
   - **ID-based Ops (Update/Delete/Toggle)**: Prompt for ID, parse to `int`, find match.

## 6. Error Handling
- **Input Validation**: Use `try-except` blocks when converting user input string to `int` (menu choices and IDs).
- **Graceful Failures**: If a search for a Task ID fails, return a standardized error message to the user rather than crashing.
- **Constraint Enforcement**: Enforce mandatory title presence before creating a task.

## 7. Implementation Steps (Tasks)
1. Define Task data model/structure.
2. Initialize global/application state (task list and ID counter).
3. Implement core data manipulation functions (CRUD logic).
4. Implement CLI menu loop.
5. Create UI-specific input/output functions.
6. Assemble into a single execution script.

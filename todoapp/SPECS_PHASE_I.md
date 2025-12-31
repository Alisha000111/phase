# Phase I Specification: Minimal Console MVP

## 1. Overview
The goal of Phase I is to deliver a functional, single-user, in-memory Todo application via a Python console interface. This phase focuses on core logic and basic state management without persistence or networking.

## 2. Compliance
This specification is written in accordance with the project Constitution and adheres to the "Spec-Driven Development" (SDD) mandate.

## 3. Data Model
A Task object consists of the following fields:

| Field | Type | Constraints |
| :--- | :--- | :--- |
| `id` | Integer | Auto-incrementing, unique within runtime session |
| `title` | String | Non-empty, max 100 characters |
| `description` | String | Optional, max 500 characters |
| `is_completed` | Boolean | Defaults to `False` |

## 4. User Stories
- **US1: Add Task** - As a user, I want to create a new task with a title and optional description so that I can track my work.
- **US2: View Task List** - As a user, I want to see a list of all my tasks (ID, status, and title) so that I know what I have to do.
- **US3: Update Task** - As a user, I want to edit the title or description of an existing task by its ID.
- **US4: Delete Task** - As a user, I want to remove a task from my list by its ID so that it is no longer tracked.
- **US5: Toggle Completion** - As a user, I want to mark a task as completed or incomplete so that I can track progress.

## 5. Interaction Flow (CLI)
The application will run in a loop with a numerical menu:
```text
=== Evolution of Todo: Phase I ===
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Toggle Task Status
6. Exit
Select an option:
```

## 6. Acceptance Criteria
- **Add Task**: After selecting option 1 and entering a title, the task is added to the in-memory list. The user is notified of success.
- **View Tasks**: Selecting option 2 displays a formatted table or list of all tasks. If no tasks exist, show a message: "Your task list is empty."
- **Update Task**: Selecting option 3 prompts for Task ID. If found, user provides new details. If not found, show error.
- **Delete Task**: Selecting option 4 prompts for Task ID. Task is removed from the list.
- **Toggle**: Selecting option 5 prompts for Task ID. Successfully flips `is_completed` state.

## 7. Error Handling
- **Invalid Input**: The application must handle non-numeric menu choices without crashing.
- **Missing Task**: If a user tries to Update, Delete, or Toggle a Task ID that does not exist, the app must display: "Error: Task with ID [ID] not found."
- **Empty Title**: Attempting to create a task with an empty or whitespace-only title must be rejected with an error message.

## 8. Exclusions
- No databases (Neo4j, PostgreSQL, SQLModel are NOT to be used)
- No local file storage (JSON, CSV, DB files are NOT to be used)
- No user authentication or login
- No API endpoints or web servers
- No third-party dependencies outside of Python standard library

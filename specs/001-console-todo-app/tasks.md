---
description: "Task list for In-Memory Python Console Todo Application implementation"
---

# Tasks: In-Memory Python Console Todo Application (Phase I)

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan
- [X] T002 Initialize Python 3.13+ project with UV dependencies
- [X] T003 [P] Create requirements.txt file with standard library dependencies
- [X] T004 [P] Set up src/todo_app directory structure
- [X] T005 [P] Create tests directory structure

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T006 Create Todo model in src/todo_app/models/todo.py
- [X] T007 Create TodoList model in src/todo_app/models/todo_list.py
- [X] T008 [P] Create todo service in src/todo_app/services/todo_service.py
- [X] T009 [P] Create console interface in src/todo_app/cli/console_interface.py
- [X] T010 Create main application entry point in src/todo_app/main.py
- [X] T011 Create configuration management in src/todo_app/config.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and Manage Todo Items (Priority: P1) 🎯 MVP

**Goal**: Enable users to add, view, update, delete, and mark todo items as completed through a console interface

**Independent Test**: Can be fully tested by running the application and performing all five basic operations (add, view, update, delete, mark complete) with various inputs and verifying the console output is clear and consistent

### Implementation for User Story 1

- [X] T012 [P] [US1] Implement Todo model with id, title, completed attributes in src/todo_app/models/todo.py
- [X] T013 [P] [US1] Implement TodoList model with todos list and next_id in src/todo_app/models/todo_list.py
- [X] T014 [US1] Implement add_todo method in src/todo_app/services/todo_service.py
- [X] T015 [US1] Implement get_all_todos method in src/todo_app/services/todo_service.py
- [X] T016 [US1] Implement update_todo method in src/todo_app/services/todo_service.py
- [X] T017 [US1] Implement delete_todo method in src/todo_app/services/todo_service.py
- [X] T018 [US1] Implement mark_complete method in src/todo_app/services/todo_service.py
- [X] T019 [US1] Implement console menu display in src/todo_app/cli/console_interface.py
- [X] T020 [US1] Implement user input handling in src/todo_app/cli/console_interface.py
- [X] T021 [US1] Integrate service methods with console interface in src/todo_app/cli/console_interface.py
- [X] T022 [US1] Create main application loop in src/todo_app/main.py
- [X] T023 [US1] Add console output formatting for todos in src/todo_app/cli/console_interface.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Handle Invalid User Input (Priority: P2)

**Goal**: Ensure the application handles invalid input gracefully without crashing

**Independent Test**: Can be tested by providing various invalid inputs (non-existent todo IDs, invalid commands) and verifying the application displays appropriate error messages without terminating

### Implementation for User Story 2

- [X] T024 [P] [US2] Add input validation for todo IDs in src/todo_app/services/todo_service.py
- [X] T025 [P] [US2] Add input validation for todo titles in src/todo_app/services/todo_service.py
- [X] T026 [US2] Implement error handling for invalid commands in src/todo_app/cli/console_interface.py
- [X] T027 [US2] Add error messages for non-existent todo IDs in src/todo_app/services/todo_service.py
- [X] T028 [US2] Ensure application continues running after invalid input in src/todo_app/main.py
- [X] T029 [US2] Add validation for empty todo descriptions in src/todo_app/services/todo_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Maintain In-Memory State (Priority: P3)

**Goal**: Ensure todo items persist in memory during the application session

**Independent Test**: Can be tested by adding items, performing operations on them, and verifying the state remains consistent throughout the session until application termination

### Implementation for User Story 3

- [X] T030 [P] [US3] Verify in-memory persistence works correctly in src/todo_app/models/todo_list.py
- [X] T031 [US3] Implement proper cleanup on application exit in src/todo_app/main.py
- [X] T032 [US3] Add state consistency checks during operations in src/todo_app/services/todo_service.py
- [X] T033 [US3] Test session persistence across different operations in src/todo_app/cli/console_interface.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T034 [P] Add docstrings to all functions and classes in src/todo_app/
- [X] T035 [P] Add logging for application events in src/todo_app/main.py
- [X] T036 Code cleanup and refactoring
- [X] T037 [P] Create README.md with setup instructions
- [X] T038 [P] Add unit tests for todo models in tests/unit/test_todo.py
- [X] T039 [P] Add unit tests for todo service in tests/unit/test_todo_service.py
- [X] T040 [P] Add integration tests for console interface in tests/integration/test_console_interface.py
- [X] T041 Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement Todo model with id, title, completed attributes in src/todo_app/models/todo.py"
Task: "Implement TodoList model with todos list and next_id in src/todo_app/models/todo_list.py"

# Launch all service methods for User Story 1 together:
Task: "Implement add_todo method in src/todo_app/services/todo_service.py"
Task: "Implement get_all_todos method in src/todo_app/services/todo_service.py"
Task: "Implement update_todo method in src/todo_app/services/todo_service.py"
Task: "Implement delete_todo method in src/todo_app/services/todo_service.py"
Task: "Implement mark_complete method in src/todo_app/services/todo_service.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
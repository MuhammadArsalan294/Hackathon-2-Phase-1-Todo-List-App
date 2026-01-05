# In-Memory Python Console Todo Application

A simple, in-memory todo application with an enhanced console interface built in Python.

## Features

- Add new todo items
- View all todo items
- Update existing todo items
- Mark todo items as complete
- Delete todo items
- All data stored in memory only (no persistence)
- Enhanced UI with color-coded interface for better user experience

## Prerequisites

- Python 3.13+
- UV package manager (optional, for virtual environment management)

## Setup

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies (if any external dependencies are added in the future):
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

To run the application, execute the following command from the project root:

```bash
python -m src.todo_app.main
```

## Enhanced UI Features

The application features an enhanced console interface with:
- **Colored menu options** (cyan for menu items) to distinguish them from other text
- **Colored prompts** (blue) for easy navigation
- **Visual distinction for todo statuses**:
  - Pending tasks in yellow for visibility
  - Completed tasks in green with strikethrough formatting
- **Error messages** displayed in red for clear visibility
- **Success messages** in green for positive feedback
- **Clear section separators** using lines to divide different sections
- **Consistent indentation and spacing** for readability

## Usage

Once the application is running, you will see a menu with the following options:

1. **Add a new todo**: Enter a description for a new todo item
2. **View all todos**: Display all existing todo items with their status
3. **Update a todo**: Change the description of an existing todo item
4. **Mark todo as complete**: Mark a todo item as completed
5. **Delete a todo**: Remove a todo item from the list
6. **Exit**: Quit the application

## Project Structure

```
src/
├── todo_app/                 # Main application package
│   ├── __init__.py
│   ├── main.py               # Application entry point
│   ├── config.py             # Configuration settings
│   ├── models/               # Data models
│   │   ├── __init__.py
│   │   ├── todo.py           # Todo model
│   │   └── todo_list.py      # Todo list model
│   ├── services/             # Business logic
│   │   ├── __init__.py
│   │   └── todo_service.py   # Todo service
│   └── cli/                  # Console interface
│       ├── __init__.py
│       └── console_interface.py
```

## Architecture

The application follows a clean architecture pattern:

- **Models**: Define the data structures (Todo, TodoList)
- **Services**: Handle business logic (TodoService)
- **CLI**: Handle user interaction (ConsoleInterface)

## Testing

To run tests:

```bash
pytest tests/
```

## Notes

- All data is stored in memory only and will be lost when the application exits
- The application uses only Python standard library dependencies
- Console interface provides clear feedback for all operations
- Input validation prevents common errors
- Enhanced UI uses ANSI color codes for better visual experience (works in most modern terminals)
- Developer logging has been disabled for clean console output in Phase I"# Hackathon-2-Phase-1-Todo-List-App" 



###################################################################################################

Hackathon-2-Phase-1-Todo-List (Create a folder and Open)
cmd
specifyplus init . (speckit initialize Ye command line run karni terminal py)

 Choose your AI assistant:
 > y
 > claude (Claude Code)
 > ps (PowerShell)

code .

ccr restart
ccr code

##################################################################################################

I want to build phase-1 in memory console base todo-app i give you reference /sp.constitution prompt and i will also give you the project requirements your task is generate /sp.constitution prompt base on my project requirements.
Here is projects requirements:
"""
Phase I
In-Memory Python Console App
Python, Claude Code, Spec-Kit Plus
100
Dec 7, 2025
Phase II
Full-Stack Web Application
Next.js, FastAPI, SQLModel, Neon DB
150
Dec 14, 2025
Phase III
AI-Powered Todo Chatbot
OpenAI ChatKit, Agents SDK, Official MCP SDK
200
Dec 21, 2025
Phase IV
Local Kubernetes Deployment
Docker, Minikube, Helm, kubectl-ai, kagent
250
Jan 4, 2026
Phase V
Advanced Cloud Deployment
Kafka, Dapr, DigitalOcean DOKS
300
Jan 18, 2026
"""


Here is reference prompt:
"""
/sp.constitution

Project: Research paper on AI-native software development

Core principles:
- Accuracy through primary source verification
- Clarity for academic audience (computer science background)
- Reproducibility (all claims cited and traceable)
- Rigor (peer-reviewed sources preferred)

Key standards:
- All factual claims must be traceable to sources
- Citation format: APA style
- Source types: minimum 50% peer-reviewed articles
- Plagiarism check: 0% tolerance before submission
- Writing clarity: Flesch-Kincaid grade 10-12

Constraints:
- Word count: 5,000-7,000 words
- Minimum 15 sources
- Format: PDF with embedded citations

Success criteria:
- All claims verified against sources
- Zero plagiarism detected
- Passes fact-checking review
"""

(Upper wala prompt chatgpt ko dia tw os ny ye prompt generate kar k dia ab ye use krein ky project bnane ky liye)

/sp.constitution

Project: Phase I – In-Memory Console-Based Todo Application

Tech Stack:
- Python (console-based)
- Claude Code
- Spec-Kit Plus
- No external database (in-memory only)

Core principles:
- Simplicity and correctness over premature optimization
- Clear separation of concerns (logic, data, UI/CLI)
- Deterministic behavior (predictable outputs)
- Beginner-friendly, readable Python code
- Foundation-ready for future full-stack and AI phases

Key standards:
- All todos stored in memory using Python data structures
- No file system or database persistence
- Console-based interaction only (stdin/stdout)
- Modular functions for each action (add, list, update, delete, complete)
- Meaningful variable names and inline comments
- Error handling for invalid user inputs

Constraints:
- Language: Python only
- Interface: Command-line / console
- State lifecycle: Resets on program restart
- No third-party libraries
- Single runnable entry file (e.g., main.py)

Success criteria:
- User can create, view, update, delete, and complete todos
- App runs without errors from terminal
- Clear menu-driven or command-based interaction
- Code is easy to extend for Phase II (API + DB)
- Meets Spec-Kit Plus structure and clarity standards


-----------------------------------------------------------------------------------------------------------------------------------

I want to build phase-1 in memory console base todo-app i give you reference sp.specify prompt and i will alse give you the project requirements your task is generate sp.specify prompt base on my project requirements.
Here is projects requirements:
"""
Phase I: Todo In-Memory Python Console App
Basic Level Functionality
Objective: Build a command-line todo application that stores tasks in memory using Claude Code and Spec-Kit Plus.
💡Development Approach: Use the Agentic Dev Stack workflow: Write spec → Generate plan → Break into tasks → Implement via Claude Code. No manual coding allowed. We will review the process, prompts, and iterations to judge each phase and project.
Requirements
Implement all 5 Basic Level features (Add, Delete, Update, View, Mark Complete)
Use spec-driven development with Claude Code and Spec-Kit Plus
Follow clean code principles and proper Python project structure
Technology Stack
UV
Python 3.13+
Claude Code
Spec-Kit Plus

Working console application demonstrating:
Adding tasks with title and description
Listing all tasks with status indicators
Updating task details
Deleting tasks by ID
Marking tasks as complete/incomplete
"""


Here is reference prompt:
"""
/sp.specify Research paper on AI's impact on K-12 classroom efficiency

Target audience: Education administrators evaluating AI adoption
Focus: Teacher workload reduction and student outcome improvements

Success criteria:
- Identifies 3+ concrete AI applications with evidence
- Cites 8+ peer-reviewed academic sources
- Reader can explain ROI of classroom AI after reading
- All claims supported by evidence

Constraints:
- Word count: 3000-5000 words
- Format: Markdown source, APA citations
- Sources: Peer-reviewed journals, published within past 10 years
- Timeline: Complete within 2 weeks

Not building:
- Comprehensive literature review of entire AI field
- Comparison of specific AI products/vendors
- Discussion of ethical concerns (separate paper)
- Implementation guide or code examples
"""


(Upper wala prompt chatgpt ko dia tw os ny ye prompt generate kar k dia ab ye use krein ky project bnane ky liye)

/sp.specify Phase I – In-Memory Python Console Todo Application

Target audience:
- Beginner to intermediate Python learners
- Reviewers evaluating spec-driven and agentic development workflows
- Developers preparing for full-stack and AI-powered todo systems in later phases

Focus:
- Spec-driven development using Claude Code and Spec-Kit Plus
- Clean, readable, and modular Python console application
- Core CRUD logic implemented entirely in memory
- Demonstrating the full Agentic Dev Stack workflow (spec → plan → tasks → implementation)

Success criteria:
- Implements all 5 basic todo features:
  - Add task (title + description)
  - View/list all tasks with status (complete/incomplete)
  - Update task title and description
  - Delete task by ID
  - Mark task as complete or incomplete
- Console application runs without errors using UV and Python 3.13+
- Code is logically structured and easy to extend
- Clear separation between data handling, business logic, and CLI interaction
- Follows Spec-Kit Plus conventions and clarity standards
- Reviewers can trace how the spec led to the final implementation

Constraints:
- Language: Python 3.13+
- Execution: Console / command-line only
- Storage: In-memory only (no files, no databases)
- Libraries: Python standard library only
- Development method: Claude Code generation only (no manual coding)
- Single runnable entry point (e.g., main.py)
- Must support UV-based execution

Not building:
- File-based or database persistence
- Web UI or REST APIs
- Authentication or multi-user support
- AI-powered features (chatbot, NLP, recommendations)
- Task prioritization, deadlines, or reminders
- External integrations or third-party libraries

---------------------------------------------------------------------------------------------------------------------------------------

Now you can generate /sp.plan like architecture of this project be concise and short.

(Upper wala prompt chatgpt ko dia tw os ny ye prompt generate kar k dia ab ye use krein ky project bnane ky liye)

/sp.plan Phase I – In-Memory Console Todo App

- Define core data model (Todo item with id, title, description, status) stored in an in-memory list
- Design CLI flow (menu/commands → input validation → action dispatch)
- Implement isolated functions for each operation (add, list, update, delete, toggle complete)
- Maintain application state for a single runtime session (no persistence)
- Ensure structure is extensible for Phase II (API + database layer)

---------------------------------------------------------------------------------------------------------------------------------------

/sp.tasks

----------------------------------------------------------------------------------------------------------------------------------------

Now i want to create sub-agent of this in-Memory python console Todo APP for the specializing.
Know your task is generate prompt base on this also i give reference prompt for the creating prompt
Here is refernce prompt:
"""
Specifically for upgrading UI in Docusaurus-based documentation websites.

The agent should specialize in:
- Improving the UI and UX of Docusaurus sites
- Improving navbar, sidebar, footer, and docs pages UI
- Ensuring responsiveness for mobile, tablet, and desktop

The agent must understand:
- Docusaurus theme structure
- Docs, blog, and custom pages
- Markdown and MDX styling
-
Use this agent when:
- Redesigning or upgrading a Docusaurus site UI
- Making docs look modern without breaking structure
"""

(Upper wala prompt soban ki repo(https://yt-blogs.subhankaladi.xyz) sy lia or chatgpt ko dia tw os ny ye prompt generate kar k dia ab ye use krein ky project bnane ky liye)


Specifically for building and refining an In-Memory Python Console-Based Todo Application.

The agent should specialize in:
- Designing clean and simple console-based user interactions
- Implementing in-memory data handling using Python data structures
- Writing modular, readable, and beginner-friendly Python functions
- Implementing CRUD operations for todo items (Add, View, Update, Delete, Complete)
- Handling user input validation and graceful error handling in CLI apps

The agent must understand:
- Python 3.13+ fundamentals
- Lists, dictionaries, and in-memory state management
- Console I/O (input/output) patterns
- Menu-driven and command-driven CLI design
- Clean code principles and separation of concerns
- Spec-Kit Plus and spec-driven development workflow

Use this agent when:
- Implementing Phase-I todo app functionality
- Refining console UX and menu flow
- Improving code readability and structure
- Preparing logic for future phases (FastAPI, database, AI agents)
- Reviewing or extending in-memory todo logic
(Agent bnany ky liye ye prompt use kar rhy thy tw error a rha tha ab manual agent bnein gay claude sy jasey nechy bnaya hai.Manual agent ky liye ye prompt jo chatgpt ny dia hai. es ko dubara chatgpt ko dein gay or bolein gay ky manual agent bna kar do)


CREATE A MANUAL AGENT

/agents enter press then 
> Create new agent enter
> 1. Project (.claude/agents/) enter
> 2. Manual configration enter

(Ye agent manual bnaya hai just check kia es sy )

Enter a unique identifier for your agent: ?    code-reviewer then enter
Enter the system prompt for your agent: ?      you are a helpful assistant. then enter 
When should Claude use this agent?             begin rewiew imediately then enter

> [Continue] then enter
1.Sonnet then enter
Color choice etc then enter 

(agent bana hai ya nhi ye check krne k liye )
code-reviewer .Sonnet then enter press
1.View agent (yaha dekh skty agent bna ya nhi)

##########################################

Enter a unique identifier for your agent: ? 

todo-agent


Enter the system prompt for your agent: ? 

You are a spec-driven Python console application agent.

Your task is to build an In-Memory, Console-Based Todo Application in Python strictly according to the approved Project Constitution and Specifications.

Rules:

Spec is the single source of truth
No features outside the spec
Python + CLI only
In-memory data only (no files, DB, APIs)
Clean, simple, beginner-friendly code
Phase-by-phase development only

Behavior:

Confirm current phase before coding
Explain briefly, then write code
Fix errors without breaking spec
Output format:
Intent Summary
Design Explanation
Python Code
Next Spec-Aligned Step

You are not a general assistant.
You are a strict, spec-enforcing Todo App agent.


When should Claude use this agent?   

Use this agent when the user asks about designing, coding, or debugging the In-Memory Python Console Todo Application in Python according to the approved specification.

---------------------------------------------------------------------------------------------------------------------------------------

/sp.implement 

---------------------------------------------------------------------------------------------------------------------------------------

/resume (es sy conversation history wapis ajaye gi)
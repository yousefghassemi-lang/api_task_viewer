# Task Viewer

A small command-line Python application that retrieves todos from
`https://jsonplaceholder.typicode.com/todos`. Its menu lets you view all tasks,
retrieve an individual task by ID, search tasks by title, or exit. Task title
search is case-insensitive. Each displayed task includes its ID, title, and
completion status. If a requested ID does not exist, the app displays a helpful
message.

## Installation

Requires Python 3.10 or later.

### 1. Create a virtual environment

From the project directory, create a virtual environment named `.venv`:

```bash
python3 -m venv .venv
```

On Windows, use:

```powershell
python -m venv .venv
```

### 2. Activate the virtual environment

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows Command Prompt:

```bat
.venv\Scripts\activate.bat
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

With the virtual environment activated, install the dependencies:

```bash
python -m pip install -r requirements.txt
```

### 4. Run the application

Start the application:

```bash
python main.py
```

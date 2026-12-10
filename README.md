# Task Viewer

A small command-line Python application that retrieves todos from
`https://jsonplaceholder.typicode.com/todos`. Its menu lets you view all tasks,
retrieve an individual task by ID, search tasks by title, or exit. Task title
search is case-insensitive. Each displayed task includes its ID, title, and
completion status. If a requested ID does not exist, the app displays a helpful
message.

## Install and run

Requires Python 3.10 or later. Install the dependency with:

```bash
python3 -m pip install -r requirements.txt
```

Then start the application:

```bash
python3 main.py
```
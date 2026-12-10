from dataclasses import dataclass

import requests

API_URL = "https://jsonplaceholder.typicode.com/todos"


@dataclass(frozen=True)
class Task:
    id: int
    title: str
    completed: bool


def _parse_task(payload: object) -> Task:
    if (
        not isinstance(payload, dict)
        or type(payload.get("id")) is not int
        or not isinstance(payload.get("title"), str)
        or not isinstance(payload.get("completed"), bool)
    ):
        raise ValueError("The API response contains an invalid task.")

    return Task(
        id=payload["id"],
        title=payload["title"],
        completed=payload["completed"],
    )


def fetch_tasks() -> list[Task]:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    payload = response.json()

    if not isinstance(payload, list):
        raise ValueError("The API response must be a list of tasks.")

    return [_parse_task(item) for item in payload]


def fetch_task(task_id: int) -> Task | None:
    response = requests.get(f"{API_URL}/{task_id}", timeout=10)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    payload = response.json()

    if payload == {}:
        return None

    return _parse_task(payload)
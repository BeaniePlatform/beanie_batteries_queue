"""Deprecated: the queue is part of Beanie, import it from ``beanie.queue``."""

from beanie.queue import (
    DependencyType,
    Priority,
    Queue,
    Runner,
    State,
    Task,
    Worker,
)

__all__ = [
    "Task",
    "Queue",
    "Worker",
    "Runner",
    "State",
    "Priority",
    "DependencyType",
]
__version__ = "0.5.0"

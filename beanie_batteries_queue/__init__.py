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

# 0.4.0 bound these submodules on import: ``package.task.State`` works
from beanie_batteries_queue import queue as queue
from beanie_batteries_queue import runner as runner
from beanie_batteries_queue import task as task
from beanie_batteries_queue import worker as worker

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

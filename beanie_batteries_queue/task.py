"""Deprecated: use ``beanie.queue.task``."""

from beanie.queue.task import DependencyType, Priority, Queue, State, Task

__all__ = ["Task", "State", "Priority", "DependencyType", "Queue"]

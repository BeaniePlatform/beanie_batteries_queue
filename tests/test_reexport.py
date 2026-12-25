import subprocess
import sys
from importlib import import_module

import pytest

import beanie.queue
import beanie_batteries_queue

SUBMODULES = {
    "queue": ["Queue"],
    "runner": ["Runner", "Task", "Worker"],
    "scheduled_task": ["ScheduledTask", "Task", "State"],
    "task": ["Task", "State", "Priority", "DependencyType", "Queue"],
    "worker": ["Worker"],
}


def test_package_names_are_the_ones_from_beanie():
    assert beanie_batteries_queue.__all__ == beanie.queue.__all__
    for name in beanie.queue.__all__:
        assert getattr(beanie_batteries_queue, name) is getattr(
            beanie.queue, name
        )


@pytest.mark.parametrize("module,names", SUBMODULES.items())
def test_submodule_names_are_the_ones_from_beanie(module, names):
    old = import_module(f"beanie_batteries_queue.{module}")
    new = import_module(f"beanie.queue.{module}")
    for name in names:
        assert getattr(old, name) is getattr(new, name)


def test_importing_the_package_binds_the_submodules_as_0_4_0_did():
    # a fresh interpreter: any import of a submodule binds it too
    code = """
import beanie_batteries_queue as package

assert package.task.State is package.State
assert package.queue.Queue is package.Queue
assert package.worker.Worker is package.Worker
assert package.runner.Runner is package.Runner
assert not hasattr(package, "scheduled_task")

from beanie_batteries_queue.scheduled_task import ScheduledTask

assert package.scheduled_task.ScheduledTask is ScheduledTask
"""
    subprocess.run([sys.executable, "-c", code], check=True)

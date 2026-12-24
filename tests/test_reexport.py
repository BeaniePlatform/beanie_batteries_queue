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

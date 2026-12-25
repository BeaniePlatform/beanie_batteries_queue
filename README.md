> **Deprecated: beanie-batteries-queue is no longer maintained. The task queue is part of Beanie from 2.4.0, as `beanie.queue`.**

# Task Queue

Install Beanie and change your imports:

```shell
pip install "beanie>=2.4.0,<3"
```

| Before                                                        | After                                               |
|---------------------------------------------------------------|-----------------------------------------------------|
| `from beanie_batteries_queue import Task, Worker`             | `from beanie.queue import Task, Worker`             |
| `from beanie_batteries_queue.scheduled_task import ScheduledTask` | `from beanie.queue.scheduled_task import ScheduledTask` |

Version 0.5.0 is the last release of this package. It contains no code of its own: it depends on
`beanie>=2.4.0,<3` and re-exports `beanie.queue`, so existing imports keep working. Beanie 3 has a different queue,
which this package does not wrap. It requires
Python 3.10 or newer, as Beanie does.

The documentation is in the [Beanie docs](https://beanie-odm.dev/), section Batteries, Queue. The source code
lives in [the Beanie repository](https://github.com/BeaniePlatform/beanie/tree/v2/beanie/queue).

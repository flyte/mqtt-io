"""Check ordering of queued MQTT operations."""
import asyncio

from mqtt_io.utils import PriorityCoro


def test_priority_coro_stable_order() -> None:
    """Subscriptions take precedence, then publications run in creation order."""
    async def run() -> list[str]:
        queue: asyncio.PriorityQueue[PriorityCoro] = asyncio.PriorityQueue()

        async def operation(label: str) -> str:
            return label

        for label, priority in [
            ("initial", 3),
            ("subscribe", 1),
            ("other", 3),
            ("command", 3),
            ("status", 3),
        ]:
            queue.put_nowait(PriorityCoro(operation(label), priority))

        return [await queue.get_nowait().coro for _ in range(queue.qsize())]

    assert asyncio.run(run()) == [
        "subscribe", "initial", "other", "command", "status"
    ]

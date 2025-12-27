import asyncio
from collections.abc import AsyncIterator
from app.models import StatusEvent


async def status_stream() -> AsyncIterator[StatusEvent]:
    yield StatusEvent(step="analyzing")
    await asyncio.sleep(0)

    yield StatusEvent(step="searching")
    await asyncio.sleep(0)

    yield StatusEvent(step="generating")

import pytest, asyncio
from earthquake_sentinel.fetcher import RealtimeFetcher
from earthquake_sentinel.store import QuakeStore

@pytest.mark.asyncio
async def test_fetch():
    events = await RealtimeFetcher.get_hourly_events()
    assert len(events) > 0
    assert "mag" in events[0]

def test_store():
    QuakeStore.upsert_bulk([{"id":"test","mag":9.0,"time":"2024-01-01"}])
    assert QuakeStore.fetch(min_mag=8)

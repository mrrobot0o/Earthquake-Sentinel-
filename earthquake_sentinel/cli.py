import click, asyncio, json
from earthquake_sentinel.fetcher import RealtimeFetcher
from earthquake_sentinel.store import QuakeStore
from earthquake_sentinel.notifier import Notifier

@click.group()
def cli():
    """Earthquake Sentinel CLI"""
@cli.command()
def sync():
    """Pull latest hour and store."""
    loop = asyncio.get_event_loop()
    events = loop.run_until_complete(RealtimeFetcher.get_hourly_events())
    QuakeStore.upsert_bulk(events)
    click.echo(f"Synced {len(events)} events")

@cli.command()
@click.option("--min-mag", default=4.5)
def alert(min_mag):
    """Send alerts for events above threshold."""
    events = QuakeStore.fetch(min_mag=min_mag)
    for ev in events:
        msg = f"M{ev['mag']} {ev['place']} at {ev['time']}"
        Notifier.discord(msg)

if __name__ == "__main__":
    cli()

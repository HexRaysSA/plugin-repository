# Download counts per HCLI plugin, from the Hex-Rays API's public stats endpoint
# (GET /api/plugins/community/stats). The API aggregates its own download-redirect
# events, so only totals ever reach this build: no callers, no events.
#
# A count is a download redirect, not an install: installs, upgrades and dependency
# pulls all hit the same URL. Good enough to rank on, not a user count.
#
# Keyed on the exact (name, host) of the HCLI index, like install_ref.py: the API
# records each download under the identity it read from this same index.
#
# The build never fails on this: when the endpoint is unreachable the counts are left
# out and the site falls back to ranking on stars alone.

import logging
import os
import time

import requests

logger = logging.getLogger(__name__)

# The endpoint is our own, but the counts it returns feed the public ranking: anything
# out of shape is refused whole rather than half-trusted.
MAX_BYTES = 5 * 1024 * 1024
MAX_ROWS = 20_000
ATTEMPTS = 2


def _count(value) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"not a count: {value!r}")
    return max(0, value)


def _fetch(url: str) -> dict:
    for attempt in range(1, ATTEMPTS + 1):
        try:
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            if len(response.content) > MAX_BYTES:
                raise ValueError(f"response of {len(response.content)} bytes")
            return response.json()
        except Exception:
            if attempt == ATTEMPTS:
                raise
            time.sleep(5)
    raise AssertionError("unreachable")


def load_download_stats(url: str | None) -> dict[tuple[str, str], tuple[int, int]] | None:
    """{(name, host): (downloads in the window, downloads all time)}, or None when there
    is no URL, the endpoint cannot be read, or it has no counts at all (an empty list
    means a broken source more often than a catalog nobody installs from, and zeros
    for everyone would rank worse than stars alone)."""
    if not url:
        return None
    try:
        doc = _fetch(url)
        rows = doc["plugins"]
        if not isinstance(rows, list) or not rows or len(rows) > MAX_ROWS:
            raise ValueError(f"unexpected plugin list ({type(rows).__name__}, {len(rows) if isinstance(rows, list) else '-'} rows)")
        stats = {
            (str(row["name"]), str(row["host"])): (_count(row["downloads_recent"]), _count(row["downloads_total"]))
            for row in rows
        }
    except Exception as e:  # noqa: BLE001 -- any failure means "no stats", never a failed build
        logger.warning("Download stats unavailable (%s): %s; ranking falls back to stars", url, e)
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::warning title=Download stats unavailable::{e}; ranking falls back to stars")
        return None
    logger.info("Download stats: %d plugins (window %s days)", len(stats), doc.get("window_days"))
    return stats

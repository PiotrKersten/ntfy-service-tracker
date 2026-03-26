#!/usr/bin/env python3
"""
Fetches alert from database and generates URL: /alerts?state=...
"""
import sys

from config import DEFAULT_ALERT_ID
from db import AlertRepository
from url_builder import AlertLinkBuilder


def main(alert_id: int = DEFAULT_ALERT_ID) -> None:
    repo = AlertRepository()
    builder = AlertLinkBuilder()

    alert = repo.get_alert(alert_id)
    if not alert:
        print(f"Alert with id={alert_id} not found in database.", file=sys.stderr)
        sys.exit(1)
    print(alert)

    url = builder.build_url_for_alert(alert.id)
    print(url)
    print(f"# alert id={alert.id} created_at={alert.created_at}", file=sys.stderr)


if __name__ == "__main__":
    main()

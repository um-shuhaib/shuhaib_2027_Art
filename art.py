#!/usr/bin/env python3
"""
SHUHAIB 2027 - GitHub contribution graph art, automated.

How it works:
- pixel-days.json has the 98 days to commit on (5 rows high, Mon-Fri).
- Letters are 3 squares wide, with 2 blank squares between letters
  and 3 blank squares between the words. I is 1 square wide, so the
  wider spacing still fits in GitHub's 53-week graph.
- Run this once a day. If today (Asia/Kolkata) is a pixel day, it makes
  1 empty commit dated today at 12:00 IST and pushes them.
  If today is not a pixel day, it does nothing.
- The GitHub Action in .github/workflows/daily-art.yml runs it daily.

Usage:
  python3 art.py                 # normal daily run
  python3 art.py --dry-run       # show what it would do, no commits
  python3 art.py --date 2027-02-08 --dry-run   # test one date
"""
import argparse
import json
import os
import subprocess
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
PIXEL_DAYS = json.loads((HERE / "pixel-days.json").read_text())
COMMITS_PER_DAY = int(os.environ.get("COMMITS_PER_DAY", "1"))
IST = ZoneInfo("Asia/Kolkata")


def run(cmd, env=None):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True, env=env)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--date", help="YYYY-MM-DD, to test / backfill one day")
    p.add_argument("--dry-run", action="store_true")
    args = p.parse_args()

    today = date.fromisoformat(args.date) if args.date else datetime.now(IST).date()
    today_s = today.isoformat()
    print(f"Today (IST): {today_s} {today.strftime('%A')}")

    if today_s not in PIXEL_DAYS:
        print("Not a pixel day. Nothing to commit today.")
        return 0

    print(f"Pixel day! Making {COMMITS_PER_DAY} commits for {today_s}.")
    if args.dry_run:
        print("Dry run - no commits made.")
        return 0

    name = os.environ.get("ART_NAME", "Shuhaib")
    email = os.environ.get("ART_EMAIL", "")
    if not email:
        print("ERROR: set ART_EMAIL to the email on your GitHub account.")
        print("Example: ART_EMAIL=shuhaib@users.noreply.github.com python3 art.py")
        return 1

    run(["git", "config", "user.name", name])
    run(["git", "config", "user.email", email])

    stamp = f"{today_s}T12:00:00+05:30"
    env = dict(os.environ, GIT_AUTHOR_DATE=stamp, GIT_COMMITTER_DATE=stamp)
    for i in range(1, COMMITS_PER_DAY + 1):
        run(["git", "commit", "--allow-empty", "-m",
             f"SHUHAIB 2027 - {today_s} ({i}/{COMMITS_PER_DAY})"], env=env)

    run(["git", "push", "origin", "HEAD"])
    print("Done and pushed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

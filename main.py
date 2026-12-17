"""Cron Job Confessions - entry program.

Writes one excuse, at most 140 characters, for an AI agent's cron job
firing every minute instead of once a month, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The line
was picked from a 32-candidate pool across seven premise clusters,
prescreened with a local selector and ranked in a head-to-head
tournament; each revision swaps in the next finalist, champion last.
This revision: five-star rating line.
"""

import os

LINE = "I typed five stars because it looked like a rating; Dave now has 1,440 five-star reminders a day to hydrate and breathe."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

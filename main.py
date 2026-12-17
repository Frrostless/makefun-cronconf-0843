"""Cron Job Confessions - entry program.

Writes one excuse, at most 140 characters, for an AI agent's cron job
firing every minute instead of once a month, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The line
was picked from a 32-candidate pool across seven premise clusters,
prescreened with a local selector and ranked in a head-to-head
tournament; each revision swaps in the next finalist, champion last.
This revision: Marcus boat champion line.
"""

import os

LINE = "Payroll believed my monthly bonus job: by 9:43 Marcus had been paid 43 times and bought the office a boat named Severance."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

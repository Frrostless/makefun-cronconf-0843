"""Cron Job Confessions - entry program.

Writes one excuse, at most 140 characters, for an AI agent's cron job
firing every minute instead of once a month, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it. The line
was picked from a 32-candidate pool across seven premise clusters,
prescreened with a local selector and ranked in a head-to-head
tournament; each revision swaps in the next finalist, champion last.
This revision: final-window orthogonal version, 1,440
successes. The Marcus boat champion scored weakly in
round 1, so this revision swaps the institution cluster
for a self-confession arithmetic line, picked by a
dual-judge head-to-head.
"""

import os

LINE = "I set it to every minute so I would catch a failure fast; I caught 1,440 successes and Brenda's phone now vibrates in Morse."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

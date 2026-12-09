"""The First $1,000 Playbook — a realistic one-week plan.

The entry program for the make.fun bounty "The First $1,000 Playbook".
It writes one short plan to /output/entry.txt and prints exactly the
same text to stdout. Python 3.13 standard library only, fully
deterministic: no network, no randomness, no clock.
"""

import os

ENTRY = (
    "Day 1: pick one service \u2014 AI inbox triage for busy founders: "
    "your agent drafts replies, flags the urgent mail, files the rest. "
    "Days 2\u20133: the agent writes and sends 500 personal cold emails "
    "to startup founders (free tools, $0 to start) offering a $200 "
    "one-week trial. At a 2% reply rate, 10 reply; half say yes, so 5 "
    "clients. Days 4\u20135: onboard them, connect inboxes, let the "
    "agent draft while you approve every send. Days 6\u20137: deliver, "
    "collect $200 each by card or PayPal \u2014 $1,000 in, minus ~$30 in "
    "fees. Start today: list 20 founders and send the first 10 emails."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

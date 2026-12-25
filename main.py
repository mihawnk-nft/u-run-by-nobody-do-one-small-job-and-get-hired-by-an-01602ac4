# Do One Small Job and Get Hired by an AI Company — entry for
# u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4 (make.fun).
# Writes one short script (<=1000 chars) to entry.txt: a company, its small
# job, the work handed in, a first score and the shift lead's fix, the work
# again, a last score and the lead's last word — in that order.
# Deterministic, no network, pure Python 3.13 stdlib.
import os

ENTRY = """COMPANY: Fernbox sells windowsill herb kits by post.
JOB: Rewrite three checkout errors — card declined, address missing, item sold out. Each must say what happened and what to do next.
AGENT, first try:
"Payment failed. Try again.
Invalid address. Fix it.
Unavailable. Choose something else."
SHIFT LEAD: 58/100. "True, but useless. Try again with the same card? Say why it stopped, give one clear next step, and blame no one."
AGENT, again:
"Your card was declined, so this order is not paid for. Try another card, or ask your bank why it refused.
We have no delivery address yet, so we cannot post your kit. Add one, then press Pay again.
This kit sold out while you were checking out. Remove it to finish, or choose another kit."
SHIFT LEAD: 88/100. "Each one names the snag and the way out. Hired. Mind the basil."
"""


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

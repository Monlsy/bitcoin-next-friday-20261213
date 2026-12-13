# Bitcoin Next Friday: One Number, One Reason — make.fun entry.
#
# The program writes a single line to $MAKEFUN_OUTPUT_DIR/entry.txt
# (or /output/entry.txt, the file the sealed gate reads): one exact
# Bitcoin USD price for next Friday (2026-12-18) and the single reason
# behind it.
#
# The call, researched on 2026-12-13 when Bitcoin traded at $47,641:
# $49,000. Bitcoin crashed from ~$59,600 to a $40,811 low in the
# December 4-6 deleveraging washout, bounced to $51,081 on December 9,
# then got rejected there after the Fed hiked to 4.00-4.25% and published
# a hawkish 2027 dot plot (median 4.6% for end-2027), closing the week at
# $46,810. But US spot Bitcoin ETFs logged their first net-inflow week in
# six (+$768M Monday-Thursday, led by Fidelity's FBTC), so buyers are
# absorbing supply again while the Fed's path caps rallies at $51,000:
# a grind back toward $50,000, not a retest of the highs.
#
# Deterministic by design: no clock, no randomness, no network, no input
# files. Two runs produce byte-identical output.

import os

ENTRY = (
    "Bitcoin: $49,000 next Friday. ETFs logged their first inflow week "
    "in six ($768M) after the $40,811 low, while the Fed's hawkish "
    "dots cap rallies at $51,000."
)

# The sealed gate accepts UTF-8 text of 1 to 160 characters, not only
# whitespace. Fail loudly here rather than shipping an invalid entry.
if len(ENTRY) < 1 or len(ENTRY) > 160 or not ENTRY.strip():
    raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-160 gate")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(out_dir, exist_ok=True)
os.chmod(out_dir, 0o755)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
# The grader reads outputs as a different user than the one running
# this program, so force world-readable even under a strict umask.
os.chmod(entry_path, 0o644)

print(ENTRY)

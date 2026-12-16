"""Cold email formula entry writer.

Swap ENTRY to ENTRY_B to use the alternate candidate.
"""

import os

ENTRY_A = """FORMULA: 1 specific observation + 1-sentence proof + 15-min ask. Fill every [bracket] from a real signal; delete lines you can't fill honestly.

SUBJECTS (pick one):
- [first_name], idea for [company] after [trigger]
- saw [trigger] — one thought on [pain]
- [company] + [pain]?
- 15 min on [pain], [first_name]?

Hi [first_name],

Saw [company] [trigger: hiring 6 reps / new launch] — congrats. Teams at that stage usually feel [pain: costly bottleneck] before headcount catches up. We helped [proof: similar company] cut [pain] by [number]% in [timeframe], without [feared cost].

Open to 15 min Tue 10:00 or Thu 14:00? I'll map the exact playbook to [company]. Worth a look, or should I close the loop?

FOLLOW-UP (day 3, new value, never "bumping"):
[First_name], made a 2-min teardown of how [proof company] handled [pain] after [trigger]. Want me to send it, or close the loop?

RULE: [trigger] = hiring, funding, launch, expansion. No real trigger, no send."""

ENTRY_B = """FORMULA: Sharp question + proof up front + smallest possible yes. Any product: swap [pain], [proof], [trigger].

SUBJECTS (pick one):
- how is [company] handling [pain]?
- [first_name], [proof result] for [company]?
- question on [trigger]
- worth 15 min, [first_name]?

Hi [first_name],

Quick question: as [company] [trigger: scales / new market], how are you handling [pain] today? Most teams say it quietly costs [cost: hours/deals/$] monthly. [Proof: peer company] fixed it, saw [result] in [timeframe] — happy to share how.

15 min Wed 11:00 or Fri 09:30? Wrong timing? Reply "later" for next quarter, or "close" and I will.

FOLLOW-UP (day 4, new value):
[First_name], recorded a 90-second walkthrough of [proof company]'s setup for [pain]. Send it over, or should I close the loop?

P.S. Not your area? Tell me who owns [pain] and I'll ask them instead.

RULE: Their world first, not your features. One question, one proof, one ask — stop typing."""

ENTRY = ENTRY_A


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()

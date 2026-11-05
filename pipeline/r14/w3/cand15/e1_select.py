"""E1 selection rule (coordinator audit R3 14:34Z): the operating point = the cell with the largest minimum RAW z over the 10 registered (primary)
tests, SEL 1200 imod (results/<D>/SCREEN.json from score_screen).  Ties: larger second-smallest z.  Prints the table and the winner.
  python3 -I e1_select.py D CELL[,CELL...]"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
D, cells = sys.argv[1], sys.argv[2].split(",")
V = json.loads((HERE / f"results/{D}/SCREEN.json").read_text())["variants"]
rows = []
for k in cells:
    v = V[k]
    z = v["z"] if isinstance(v["z"], list) else list(v["z"].values())
    assert len(z) == len(v["primary"]) == 10, (k, len(z))
    s = sorted(z)
    arg = min(range(10), key=lambda i: z[i])
    rows.append((s[0], s[1], k, v["primary_passed"], f'{v["primary"][arg]["comparator"]}:{v["primary"][arg]["metric"]}'))
rows.sort(reverse=True)
print("| cell | pass | min raw z | at | 2nd min |\n|---|---|---|---|---|")
for m, m2, k, p, at in rows:
    print(f"| {k} | {p} | {m:.2f} | {at} | {m2:.2f} |")
print("E1 WINNER", rows[0][2])

"""Exact first-hit probabilities for independent rolls in random order."""
from pathlib import Path
from math import prod

def successes(rolls):
    # Count successful candidates before the random order selects the winner.
    p = [1.]
    for roll in rolls:
        x = roll/100
        p = [a*(1-x) + b*x for a, b in zip(p+[0], [0]+p)]
    return p

def results(before, extra, bonus):
    left, right = successes(before), successes(extra)
    hit = 1-left[0]*right[0]
    chance = 1-(1-.08*hit)*(1-bonus/100*hit)
    original = sum(x*y*i/(i+j) for i,x in enumerate(left) if i
                   for j,y in enumerate(right)) / hit
    return f"{100*chance:.3f}% / {1/chance:.2f} / {100*chance*original:.3f}%"

if __name__ == "__main__":
    print("| Region or scenario | Eligible | r2.4 | Preview | Alternate count |")
    print("| --- | --- | --- | --- | --- |")
    for row in Path(__file__).with_name("rolls.tsv").read_text().splitlines():
        place, current, previous, old, new = row.split("\t")
        before, extra = (list(map(int, sequence.split(","))) for sequence in (old, new))
        print(f"| {place} | {len(before)} + {len(extra)} | {results(before, [], int(previous))} | "
              f"{results(before, extra, int(current))} | {results(before, extra, int(previous))} |")

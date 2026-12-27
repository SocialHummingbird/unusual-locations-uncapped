"""Repeat the archived r2.5 checks with the ten new worldwide candidates."""
from pathlib import Path
import runpy
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1]))
from locations import LOCATIONS

base = here.parent/'batch-06'
successes = runpy.run_path(str(base/'odds.py'))['successes']


def probability(previous, extra, retry):
    old, new = successes(previous), successes(extra)
    hit = 1 - old[0]*new[0]
    chance = 1 - (1-.08*hit)*(1-retry/100*hit)
    share = sum(x*y*i/(i+j) for i,x in enumerate(old) if i
                for j,y in enumerate(new)) / hit
    return chance, share


def retry(n):
    return 0 if not n else 12 if n<=20 else 8 if n<=30 else 4


def scenario(name, turn, previous, remaining):
    extra=[x.roll for x in LOCATIONS[60:] if turn>=x.first_turn]
    chance,share=probability(previous,extra,retry(len(extra)+remaining))
    old = probability(previous,[],retry(remaining))[0] if previous else 0
    before = f'{old:.2%} / {1/old:.2f}' if old else 'None'
    return (f'| {name} | {turn} | {len(previous)} + {len(extra)} | {before} | {chance:.2%} / {1/chance:.2f} '
            f'| {share:.2%} | {chance*share:.2%} |')


if __name__ == '__main__':
    assert [sum(x.first_turn<=t for x in LOCATIONS[60:]) for t in (5,8,10,15,20,25)]==[2,3,6,8,9,10]
    lines=['# Discovery rates with all options enabled','',
        'The two rates give the chance of any discovery on an eligible turn and the mean wait in eligible turns. '
        'The game pauses searches on the turn following a success. The last two columns distinguish the share of discoveries '
        'going to older types from the chance of finding one on a given turn. Older types include the vanilla locations.','',
        'The first nine cases reuse [the previous eligible rolls](../batch-06/rolls.tsv), with every type unused. '
        'The final rows hold up to eight qualifying older rolls fixed and vary the pool of unused types open to the race. '
        'Those pools include types without a suitable settlement.','',
        '| Location or older types remaining | Turn | Eligible old + new | r2.5 | Preview | Older share | Older per turn |',
        '|---|---:|---:|---:|---:|---:|---:|']
    for i, row in enumerate((base/'rolls.tsv').read_text().splitlines()[:9]):
        name,_,_,old,new=row.split('\t')
        pool=[int(n) for series in (old,new) for n in series.split(',')]
        if name=='Zanbaijin':
            example=pool
        lines.append(scenario(name,20 if i<4 else 40,pool,31))
    for count in (0,1,8,10,11,20,21,30,31):
        lines.append(scenario(f'{count} older types',40,example[:min(8,count)],count))
    lines.extend(['','## Method','',
        'For one search, calculate the exact distribution of successful rolls in each group. Shuffling gives every success the same '
        'chance to be first. With hit probability H, the chance of either search succeeding is 1 − (1 − 0.08H)(1 − retry × H). '
        'The retry drops from 12% to 8% above 20 remaining types, then to 4% above 30. These are calculations with eligibility held '
        'fixed. They are not a count of campaign turns played.',''])
    here.joinpath('odds.md').write_text('\n'.join(lines))

"""Make a local, navigable proof sheet from real campaign and battle captures."""
from pathlib import Path
from html import escape
import sys
folder = Path(__file__).resolve().parent
sys.path.insert(0, str(folder.parents[1]))
from locations import LOCATIONS, OUTCOMES
names = {s.key:s.name for s in LOCATIONS + OUTCOMES}
panels = [
 ('Regiments of Renown', 'battles', [
  ('33','33 · The Crag-Eater'),('34','34 · The Last Tram to Nuln'),
  ('63','63 · Da Last Lap Ladz'),('68','68 · The Witnesses')]),
 ('The Unslain Goat','states',[
  ('campaign-goat','Campaign map'),('equipped','Five personal items'),('goat-close','Battle model'),
  ('skills-7','Promotion · early build'),('unstaged-paths','Rank 20 · before choosing'),('embed','Embedded in the army'),('goat-wounded','Wounded in action'),('goat-return','Ready for Duty · turn 6'),
  ('return-live','Turn 6 after reloading'),('third-lung','Sawbones · Third Lung'),
  ('return-skills','Rank and traits after recovery'),('return-details','Equipment after recovery'),
  ('return-embed','Army training'),('return-embedded','With Sammy Saltspray'),
  ('cooldown','Four cooldowns'),('cooldown-detail','The Witnesses after defeat')]),
 ('After the Goat returned','states',[
  *[(f'recovery-turn-{n}',f'Turn {n}') for n in range(7,12)],
  ('recovery-assault','The Wandering Dead attack'), ('recovery-fight','The Admiral and the Goat'),
  ('recovery-contact','The Goat in combat'),('recovery-conceded','Conceded after contact'),
  ('recovery-results','Admiral 10 kills · Goat 13 kills'),
  ('recovery-outcome','Field result'), ('recovery-second','Second attack · autoresolve')]),
 ('Replacement after loss · turn 11','states',[
  ('replacement','All four available'), ('replacement-queue','Two selected'),
  ('replacement-cap','Three selected'),('replacement-all','Four for 6,500'),
  ('rehired','Intef and the four regiments'), ('replacement-after','Ten turns on each cooldown')]),
 ('Five separate saves','states',[(f'{slug}-{n}',f'{label} · rank {n}') for slug,label,level in [
    ('brass','The Brass Billy',40),('unwashed','The Unwashed',30),('changer','The Goatchanger',35),
    ('magnificent','The Magnificent',50),('refuses','The Goat Refuses',40)] for n in [20,level]]),
 ('Recruitment and combat','states',[
  ('recruitment','Recruitment panel'),('hired','Hired regiments'),('quarry','A Quarry to Drop'),
  ('quarry-used','One charge spent'),('all-change','All Change!'),('handgunners','Handgunners detached'),
  ('boiler','Boiler Overpressure'),('pressure4','Speed 60'),('exhaust-check','Speed 20'),('speed-restored','Speed 40'),
  ('ability-laps','Three Laps, No Brakes!'),('boost','The wagons accelerate'),
  ('witness-effects','Bodyguard abilities'),('witness-fight','The Witnesses in battle'),
  ('contact-tram','The Tram in action'),('goat-charge','The Goat moves in')]),
 ('Campaign checks','states',[
  ('reflection','Mirror garrison'),('reserve-19','Reserve at nineteen'),('mirror-incident','The host emerges'),
  ('mirror-roster','The Other General · enemy cards concealed'),('salvage-before','Inventory'),
  ('sale','Salvage'),('confirm','Confirmation'),('reward','Item award'),
  ('mirror-attack','Mirror assault'),('mirror-outcome','The Other General and nineteen units'),('mirror-siege','A Book in the Black Pyramid'),('mirror-defence','The garrison holds'),('autoresolve','Autoresolve forecast'),('auto-outcome','Autoresolve outcome'),
  ('suite','Companion mods'),('solo-start','Clean campaign'),('solo-presave','Before the final save'),('solo-load','Clean save reloaded'),
  ('solo-settlement','Black Pyramid after reload')]),
 ('Normal turns · before the caster correction','states',[
  ('solo-start-before','Fresh start'),('solo-load-before','Turn 1 reloaded'),
  *[(f'solo-turn-{n}',f'Turn {n}') for n in range(2,7)]]),
 ('Dilemma answers','choices',[(slug+str(n),f'{label} · {choice}') for slug,label,pair in [
  ('hatch','33',('Hatch A','Hatch B')),('horses','34',('Tow','Blockhouse')),
  ('derby','63',('Keep racing','Circuit')),('strongbox','65',('Shut','Feed')),
  ('altar','68',('Shrine','Promotion')),('ribs','69',('Undisturbed','Shaggoth'))] for n,choice in enumerate(pair)]),
]
for scale in ('140','160'):
    panels.append((scale+'% UI', scale, [(p.stem,p.stem[:2]+' · '+names[p.stem[3:]]+' ('+p.stem[3:]+')') for p in sorted((folder/scale).glob('*.webp'))]))
listed = {k for _,sub,items in panels if sub=='states' for k,_ in items}
others = [(p.stem, p.stem.replace('-',' ').capitalize()) for p in sorted((folder/'states').glob('*.webp')) if p.stem not in listed]
if others:
    panels.append(('Additional playtest captures','states',others))
html=['''<!doctype html><html lang="en-GB"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Unusual Locations Uncapped · Campaign and battle captures</title>
<style>
body{background:#11181a;color:#f0ecdd;font:16px/1.5 system-ui;margin:auto;padding:3vw;max-width:1550px}h1,h2{font-family:Georgia,serif;font-weight:400;color:#ebc992}
h1{font-size:clamp(2rem,4vw,3.6rem);margin:0}h2{font-size:1.8rem;margin:2.5rem 0 .8rem}a{color:#dfd3b4}nav{display:flex;gap:10px 24px;flex-wrap:wrap}section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,350px),1fr));gap:18px}section a{background:#192427;text-decoration:none;padding:10px 10px 14px;border:1px solid #34464a}a:hover,a:focus-visible{color:white;border-color:#e0bd76}img{display:block;width:100%;aspect-ratio:16/9;object-fit:contain;background:#0c1213;margin-bottom:.5rem}.portrait img{aspect-ratio:4/5}p{max-width:80ch}
</style>
<h1>Unusual Locations Uncapped</h1>
<p>Campaign and battle captures from the 70-location playtest. Select an image for the original size. Controlled setups and work in progress are included. See the <a href="README.md">test notes</a> for what each check establishes.</p>
<nav><a href="../../../workshop/r2.6/preview.html">Workshop slideshow</a>''']
for i,(label,_,_) in enumerate(panels):
    html.append(f'<a href="#group{i}">{label}</a>')
html.append('</nav>')
for i,(label,sub,entries) in enumerate(panels):
    kind='portrait' if sub.isdigit() else 'wide'
    html.append(f'<h2 id="group{i}">{label}</h2><section class="{kind}">')
    for stem,title in entries:
        path=sub+'/'+('ulu-ror-'+stem+'.png' if sub=='battles' else stem+'.webp')
        if not (folder/path).exists():
            if stem in {'mirror-attack','autoresolve','auto-outcome','suite','solo-start','solo-load'}:continue
            raise FileNotFoundError(path)
        title=escape(title)
        html.append(f'<a href="{path}"><img src="{path}" alt="{title}" loading="lazy">{title}</a>')
    html.append('</section>')
html.append('</html>')
(folder/'index.html').write_text('\n'.join(html)+'\n')
print(sum('<img src=' in row for row in html),'captures')

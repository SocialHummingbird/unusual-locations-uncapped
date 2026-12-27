"""Make an offline index of the captured panels. Originals stay at game resolution."""
from pathlib import Path
from html import escape
from csv import DictReader

ROOT = Path(__file__).resolve().parent


def read_choices():
    records = (ROOT/'branches-initial.txt').read_text().splitlines()
    lines = [x for x in records if x.startswith("START ") or " | " in x]
    captions = {}
    for i, line in enumerate(lines):
        if line.startswith('START '):
            _, site, index = line.split()
            title, *answers = lines[i+1].split(' | ')
            captions[site+index] = f'{title} · {answers[int(index)]}'
    assert len(captions) == 19
    return captions


def main():
    choices = read_choices()
    pages = ['''<!doctype html><html lang="en-GB"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Unusual Locations Uncapped · Campaign checks</title>
<style>
body{font:17px/1.5 system-ui;background:#111c21;color:#e5ddc8;margin:2em auto;max-width:1540px;padding:0 1.4em}
h1,h2{font:normal 2em Georgia;color:#f1da9d}a{color:#9cdbd0}nav a{margin-right:1em}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(375px,100%),1fr));gap:1.2em}
figure{margin:0;background:#0b1216;padding:.9em}img{width:100%;display:block}
input{background:#0b1216;border:1px solid #6d786f;color:inherit;padding:.42em;font:inherit;max-width:90%}
label{display:block;margin:1em 0}button{border:1px solid #6d786f;background:#193037;color:inherit;font:inherit;padding:.42em}
button:focus,input:focus,a:focus{outline:2px solid #f1da9d}
figcaption{margin:.6em 0 .15em}small{color:#b7c4bb}summary{cursor:pointer}
</style><h1>Unusual Locations Uncapped</h1>
<p>Immortal Empires · 2560 × 1440 · English. Select a picture for the full-size capture. Later forms and decisions give away the outcomes.</p>
<nav><a href="#new">48–60</a><a href="#original">1–47</a><a href="#decisions">Decisions</a><a href="#field">Campaign and battle</a><a href="README.md">Notes</a></nav>
<p>Building panels are at 140% UI scale unless marked otherwise. Use the 160% link to compare the larger text.</p>
<label hidden id="lookup">Find a location, unit or decision <input type="search" placeholder="Grail Knights" id="find"> <button type="button" id="clear">Show all</button> <small id="total" aria-live="polite"></small></label>''']
    with (ROOT/'rosters-140.tsv').open() as stream:
        rows = list(DictReader(stream, delimiter='\t'))
    if (ROOT/'rosters-160.tsv').is_file():
        with (ROOT/'rosters-160.tsv').open() as stream:
            rows += [row for row in DictReader(stream, delimiter='\t') if
                     not (ROOT/row['Capture'].replace('160/', '140/')).is_file()]
        rows.sort(key=lambda row: row['Number'])
    for new, title in [(True,'Locations 48–60'), (False,'Earlier garrisons and comparisons')]:
        pages.append(f'<h2 id="{"new" if new else "original"}">{title}</h2><section>')
        for row in rows:
            if (int(row['Number']) >= 48) != new:
                continue
            shot = row['Capture']
            assert (ROOT/shot).exists()
            panel = escape(row['Number']+' · '+row['Building'])
            troops = escape(row['UI names and counts'] or 'No defenders added')
            scale = shot.replace('140/','160/')
            link = ' · 160%' if shot.startswith('160/') else ''
            if scale != shot and (ROOT/scale).exists():
                link = f' · <a href="{scale}">160%</a>'
            pages.append(f'<figure><a href="{shot}"><img loading="lazy" alt="{panel}" src="{shot}"></a>'
                         f'<figcaption>{panel}{link}</figcaption><small>{troops}</small></figure>')
        pages.append('</section>')
    for key, folder, label in [('decisions','choices','The nineteen answers'), ('field','states','Campaign and battle')]:
        pages.append(f'<h2 id="{key}">{label}</h2><section>')
        for f in sorted((ROOT/folder).glob('*')):
            if f.suffix not in ('.png','.webp'):
                continue
            src = f.relative_to(ROOT)
            name = f.stem.replace('-',' ').title()
            if key=='decisions':
                name = escape(choices[f.stem])
            pages.append(f'<figure><a href="{src}"><img loading="lazy" alt="{name}" src="{src}"></a>'
                         f'<figcaption>{name}</figcaption></figure>')
        pages.append('</section>')
    pages.append('''<script>
const search=document.getElementById('find'), cards=Array.from(document.querySelectorAll('figure'));
function filter(){
  const q=search.value.trim().toLowerCase().replaceAll("'", "’");
  let n=0;
  for(const card of cards){
    card.hidden=!card.textContent.toLowerCase().includes(q);
    if(!card.hidden) n++;
  }
  document.getElementById('total').textContent=n+" of "+cards.length+" entries";
}
document.getElementById('lookup').hidden=false;
document.getElementById('clear').onclick=()=>{search.value='';filter();search.focus()};
search.oninput=filter;
filter();
</script>''')
    (ROOT/'index.html').write_text('\n'.join(pages)+'\n</html>\n')

if __name__ == '__main__':
    main()

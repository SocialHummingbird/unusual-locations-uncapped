from pathlib import Path
import numpy as np, os,json,shutil
from results import paths
q=Path(os.environ['Q'])/'gunnery' if 'Q' in os.environ else Path.cwd()
q.mkdir(exist_ok=True)
d=np.loadtxt('impacts.csv',delimiter=',')
names={13:'Control 1',19:'Control 2',15:'Artillery −30',16:'Artillery +90',17:'Basic −30',18:'Basic +90'}
classify={13:'base',19:'base',15:'minus',16:'plus',17:'minus',18:'plus'}
summaries=[]
values={}
for lane in range(1,7):
 rows=[]
 for index,(key,orders) in enumerate(paths.items()):
  run=index+1
  u=orders[lane-1]
  a=d[(d[:,0]==run)&(d[:,1]==lane)]
  if len(a)==0:continue
  assert np.all(a[:,2]==u)
  xy=(a[:,4:6]-np.mean(a[:,4:6],axis=0))*2
  rms=np.sqrt(np.mean((xy**2).sum(axis=1)))
  values.setdefault(lane,{}).setdefault(classify[u],[]).append(rms)
  circles=''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.5"><title>Frame {int(t)} · {int(t)/22:.2f} s</title></circle>'for (x,y),t in zip(xy,a[:,3]))
  id=chr(65+index)
  rows.append(f'''<div class="{classify[u]}" data-trial="{id}"><h3>{id} · {names[u]}</h3>
    <svg viewBox="-120 -65 240 130"><path d="M-112,0h224 M0,-57v114"/><circle class="ring" r="{rms:.2f}"/>{circles}</svg>
    <p>{len(a)} flashes · {rms:.1f} px</p></div>''')
  summaries.append([id,lane,u,names[u],len(a),round(rms,2)])
 values[lane]['html']=f'<h2>Position {lane}</h2><section>'+''.join(rows)+'</section>'
rows=[]
for i in ('A','B','C'):
 a=[s for s in summaries if s[0]==i]
 if not a:continue
 print(i,sum(s[4]for s in a),a)
for sign in ('minus','plus'):
 ratios=[]
 for lane,deltas in values.items():
  if 'base' in deltas and sign in deltas:
   ratios.append(np.mean(deltas[sign])/np.mean(deltas['base']))
 if ratios:print(sign,len(ratios),np.round(ratios,3),round(np.mean(ratios),4))
head='''<!doctype html><html lang="en-GB"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mortar fire · Unusual Locations Uncapped</title>
<style>
*{box-sizing:border-box}body{background:#101719;color:#f3ecda;font:16px/1.5 system-ui;max-width:1150px;margin:auto;padding:20px}
body>p{max-width:76ch}h1,h2{font:32px/1.1 Georgia,serif;margin-bottom:13px}h2{font-size:23px}
button{background:#203030;font:inherit;color:inherit;border:1px solid #879592;cursor:pointer;border-radius:3px;padding:5px 11px;margin-right:6px}
button[aria-pressed=true]{background:#ddc185;color:#161912}nav{padding:8px 0;background:#101719;position:sticky;top:0}
section{display:grid;grid-auto-flow:column;grid-auto-columns:1fr;gap:10px}section div{background:#192123;border-top:3px solid currentColor;padding:8px;text-align:center}
section p,h3{margin:0;font-size:15px}section p{color:#dfd8c5}
svg{width:100%;fill:currentColor;fill-opacity:.72}path,.ring{stroke:#8f928e;stroke-width:.6;fill:none}.ring{stroke:currentColor;stroke-width:1;stroke-dasharray:4,2}
a{color:#e9cd92}.base{color:#d0d8d8}.minus{color:#ffaf78}.plus{color:#79ccd3}
@media(max-width:650px){section{grid-auto-flow:row}section div{max-width:390px}}
</style>
<h1>Does the mortar shoot wide?</h1>
<p>Each dot marks one visible impact flash. Each dashed circle shows the root mean square distance from that battery’s average impact point. A larger circle means more spread in the recording. Compare the guns on the same row. They occupied the same ground and fired at the same spot from 274 metres.</p>
<p>All regiments were Empire Mortars at rank zero. <span class="base">Grey</span> marks the controls. <span class="minus">Orange</span> marks the proposed −30 penalty. <span class="plus">Blue</span> marks an exaggerated +90 test. The artillery-only and basic database entries are separate tests.</p>
<p>The camera stayed fixed. The scale is in original screen pixels. Smoke, terrain and overlapping flashes can hide impacts. Each battery fired 88 shells and the captions count the flashes we could separate. Hover over a dot to see its frame.</p>
<nav><button aria-pressed="true">All</button><button>A</button><button>B</button><button>C</button> <a href="impacts.csv">Measured flashes</a></nav>
'''
out=head+''.join(v['html']for v in values.values())+'''<script>
document.querySelectorAll('button').forEach(b=>b.onclick=()=>{
 document.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',String(b===x)));
 document.querySelectorAll('[data-trial]').forEach(x=>x.hidden=b.innerText!=='All'&&b.innerText!==x.dataset.trial);
})
</script></html>'''
(q/'index.html').write_text(out)
for x in ['impacts.csv','extract.py','hits.py','results.py','report.py'] + [key+'.csv' for key in paths]:
 if Path(x).resolve() != (q/x).resolve():shutil.copyfile(x,q/x)
(q/'summary.json').write_text(json.dumps(summaries,indent=2)+'\n')

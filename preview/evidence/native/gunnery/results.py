from pathlib import Path
import numpy as np, json
from collections import defaultdict
# Internal colour analysis uses 1280x270, a 2:1 reduction of the 2560x540 frame.
centres=np.array([316,449,584,688,832,965])
orderA=[13,15,19,16,17,18]
orderB=[15,13,16,19,18,17]
paths={'lanesA':orderA,'lanesB':orderB,'lanesC':[17,18,15,16,13,19]}
def get(tag,order):
 out=[]
 a=np.loadtxt(tag+'.csv',delimiter=',',ndmin=2)
 for row in a:
  if tag=="lanesB" and row[0]>22*330:continue
  # Fixed lanes. A brush fire on the hill falls outside this horizontal strip.
  t,x,y,n,m,dt,w,h=row
  distances=np.abs(x-centres)
  if dt>30 or y<99 or y>177 or m<8 or w*h<12:continue
  lane=distances.argmin()
  if distances[lane]>54:continue
  out.append([ord(tag[-1])-64,lane+1,order[lane],t,x,y,n,m,dt,w,h])
 return np.array(out)
def measure(a,rng):
 # Remove constant offsets from terrain/camera, within each battery and lane.
 z=2*(a[:,4:6]-np.mean(a[:,4:6],axis=0))
 square=(z*z).sum(1)
 return np.sqrt(square.mean()),np.sqrt(np.mean(rng.choice(square,(20000,len(z))),axis=1))
if __name__=='__main__':
 rng=np.random.default_rng(19161)
 shots=[]
 for name,order in paths.items():
  if not Path(name+'.csv').exists():continue
  shots.append(get(name,order))
 a=np.concatenate(shots)
 np.savetxt('impacts.csv',a,delimiter=',',fmt='%g',header='run,lane,unit,frame,x_half,y_half,pixel_frames,peak_orange_px,frames,w,h')
 by=defaultdict(list)
 for lane in range(1,7):
  for run in range(1,len(shots)+1):
   d=a[(a[:,1]==lane)&(a[:,0]==run)]
   if not len(d):continue
   id=int(d[0,2])
   # Paired statistics are raw screen-space offsets at a fixed camera position.
   sd,r=measure(d,rng)
   by[id].append((lane,r,sd))
   print(run,lane,id,len(d),np.round(d[:,4:6].mean(0),1),np.round(d[:,4:6].std(0)*2,2),round(sd,1),round(d[:,3].max()/22,2))
 # Average repeated measurements on a lane before comparing across lanes.
 def combine(keys):
  samples=defaultdict(list)
  for u in keys:
   for k,draws,val in by[u]:samples[k].append((draws,val))
  return {k:(np.mean([a for a,b in v],axis=0),np.mean([b for a,b in v])) for k,v in samples.items()}
 for left,right in [(17,18),(17,'controls'),(18,'controls'),(15,'controls'),(16,'controls')]:
  a1=combine([left])
  a2=combine([13,19] if right=='controls' else [right])
  lanes=sorted(set(a1)&set(a2))
  if not lanes:continue
  actual=np.array([a1[k][1]/a2[k][1]for k in lanes])
  ratios=np.array([a1[k][0]/a2[k][0]for k in lanes])
  estimate=np.exp(np.log(actual).mean())
  ci=np.percentile(np.exp(np.log(ratios).mean(axis=0)),[2.5,97.5])
  print('paired',left,'/',right,lanes,actual.round(3),round(estimate,3),'conditional interval',ci.round(3))

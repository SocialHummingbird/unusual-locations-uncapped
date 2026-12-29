from pathlib import Path
import numpy as np,sys
from scipy.ndimage import label,find_objects
def flashes(path):
 path=Path(path)
 a=np.load(path,mmap_mode='r')
 if path.stem=='lanesB':a=a[:22*330]
 points=[]
 for st in range(0,len(a),48):
  low=max(0,st-24)
  a0=np.unpackbits(a[low:st+72,92:192,30:132],axis=2)
  if a0.sum()==0:continue
  lab,n=label(a0,np.ones((3,3,3)))
  for idx,sl in enumerate(find_objects(lab)):
   ts,y,x=sl
   if not(st<=low+ts.start<st+48):continue
   mask=lab[sl]==idx+1
   framecounts=mask.sum((1,2));m=framecounts.max()
   area=framecounts.sum()
   if area<7 or m<3:continue
   t,ys,xs=mask.nonzero()
   points.append((low+ts.start,240+x.start+xs.mean(),92+y.start+ys.mean(),area,m,ts.stop-ts.start,x.stop-x.start,y.stop-y.start))
 p=np.array(points)
 if len(points):
  np.savetxt(path.with_suffix('.csv'),p,header='frame,x,y,count,max,n,w,h',delimiter=',',fmt=['%d','%.2f','%.2f','%d','%d','%d','%d','%d'])
  print(path,len(a),len(p),p[:,1].min(),p[:,1].max(),np.round(np.percentile(p[:,4],[0,10,50,90,100])))
  for col in range(7):
   s=p[np.abs(p[:,1]-(640+99*(col-3)))<49]
   if len(s):print(col+13,len(s),np.round(s[:,1:3].mean(0),2),np.round(s[:,1:3].std(0),2),s[:,0].min(),s[:,0].max())
for p in sys.argv[1:]:flashes(p)

# Analyse the middle strip of the staged battle for orange impact flashes.
from pathlib import Path
import sys,subprocess as sp, numpy as np
p=Path(sys.argv[1])
v=sp.Popen(['ffmpeg','-loglevel','error','-threads','6','-i',str(p),'-vf','crop=2560:540:0:(ih-540)/2,scale=1280:270:flags=fast_bilinear','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=sp.PIPE)
H,W=270,1280
n=0
buckets=[]
while data:=v.stdout.read(H*W*3):
 a=np.frombuffer(data,np.uint8).reshape(H,W,3)
 r,g,b=a.transpose(2,0,1)
 cc=(r>235)&(g>130)&(g<251)&(b<180)
 buckets.append(np.packbits(cc,axis=1))
 n+=1
 if n%250==0:print(n,flush=True)
assert v.wait()==0
m=np.array(buckets)
np.save(p.with_suffix('.npy'),m)
print('frames and maxima',n,np.unpackbits(m[::25],axis=2).sum((1,2)).max())

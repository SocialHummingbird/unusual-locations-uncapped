"""Build original weighted animal meshes. Use the installed rig contracts for gait
and combat. No model, vertex, motion or texture files are read by the exporter.
"""
from math import cos, sin, pi, sqrt
from struct import pack, pack_into
from functools import lru_cache

ROOT = 'variantmeshes/wh_variantmodels/ulu/'
PALETTE = ((221,210,176), (125,88,56), (38,30,27), (53,70,83), (230,170,55),
           (150,24,24), (255,230,128), (102,122,140), (238,223,194), (14,15,19),
           (62,46,33), (175,130,92), (48,83,97), (195,198,198), (109,16,16), (218,117,45))
# Joint IDs from the stag01 and bigcat04b rig definitions. The latter uses the
# centre head only, to match the campaign action animation set.
CAM = {1:1,4:14,8:15,12:16,19:32,20:32,27:35,30:35,33:37,36:37,37:37,
       5:43,9:43,2:2,6:4,10:6,17:8,21:10,15:19,23:19,25:21,28:23,31:25,34:25}
for i in [2,6,10,17,21,15,23,25,28,31,34]:
    CAM[i+1]=CAM[i]+1

def norm(p):
    d=sqrt(sum(x*x for x in p)) or 1
    return tuple(x/d for x in p)

def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])

def vector(v):
    return bytes(max(0,min(255,round(127.5*(x+1)))) for x in v)+b'\0'

def col(c,uv):
    u,v=uv
    return ((c%4+.08+.84*u)/4,(c//4+.08+.84*v)/4)

class Mesh:
    def __init__(self,campaign):
        self.cam=campaign
        self.verts=bytearray()
        self.indices=[]
        self.used=set()

    def v(self,p,normal,colour,bone,u,v):
        x,y,z=p
        if self.cam:
            # Enlarge the shorter, wider campaign rig at the shoulders.
            x,y,z=2.68*x,1.84*y,2.1*z
            bone=CAM[bone]
        self.used.add(bone)
        normal=norm(normal)
        t=norm(cross(normal,(0,0,1) if abs(normal[2])<.95 else (0,1,0)))
        self.verts+=pack('<4e8B',x,y,z,1,bone,0,0,0,255,0,0,0)
        self.verts+=vector(normal)+pack('<2e',*col(colour,(u,v)))+vector(t)+vector(cross(normal,t))+bytes(4)

    def rings(self,points,colour,n=12):
        # A tapered tube following successive (x, y, z, radius, joint) rings.
        base=len(self.verts)//36
        for i,(x,y,z,r,bone) in enumerate(points):
            a=points[max(0,i-1)]
            b=points[min(len(points)-1,i+1)]
            axis=norm([b[j]-a[j] for j in range(3)])
            right=norm(cross(axis,(1,0,0) if abs(axis[0])<.95 else (0,1,0)))
            up=cross(axis,right)
            for k in range(n+1):
                q=2*pi*k/n
                direction=[d*cos(q)+e*sin(q) for d,e in zip(right,up)]
                p=[f+r*d for f,d in zip((x,y,z),direction)]
                self.v(p,direction,colour,bone,k/n,i/(len(points)-1))
        self.join(base,len(points),n)

    def join(self,base,m,n):
        for i in range(m-1):
            for j in range(n):
                a=base+i*(n+1)+j
                b=a+n+1
                self.indices.extend((a,a+1,b,b,a+1,b+1))

    def oval(self,x,y,z,rx,ry,rz,colour,bone,n=12):
        base=len(self.verts)//36
        for i in range(n//2+1):
            theta=pi*(i/(n//2)-.5)
            for j in range(n+1):
                phi=2*pi*j/n
                a,b,c=cos(theta)*cos(phi),sin(theta),-cos(theta)*sin(phi)
                self.v((x+rx*a,y+ry*b,z+rz*c),(a/rx,b/ry,c/rz),colour,bone,j/n,i/(n//2))
        self.join(base,n//2+1,n)

    def goat(self):
        ball,line=self.oval,self.rings
        ball(0,1.21,-.13,.335,.415,.635,0,8,20)
        ball(0,1.27,-.485,.302,.35,.32,1,1,16)
        ball(0,1.24,.36,.30,.4,.36,1,12,16)
        line([(0,1.22,.36,.32,12),(0,1.35,.585,.32,19),(0,1.53,.735,.245,27),
              (0,1.72,.82,.208,30),(0,1.93,.94,.18,33)],0,18)
        ball(0,1.94,1.01,.192,.221,.247,1,33,18)
        ball(0,1.816,1.175,.147,.151,.18,8,33)
        ball(0,1.765,1.308,.117,.068,.069,2,33)
        ball(0,1.825,1.285,.055,.107,.058,8,33)
        line([(0,1.75,1.173,.104,33),(0,1.633,1.183,.103,33),(0,1.46,1.17,.065,33),
              (0,1.34,1.115,.002,33)],8)
        line([(0,1.402,-.671,.101,1),(0,1.57,-.835,.11,5),(0,1.741,-.90,.008,5)],8)
        # Blue-steel helmet, rolled brass brim, red plume and chin straps.
        ball(0,2.112,.974,.231,.184,.252,3,33,20)
        ball(0,2.083,.984,.257,.035,.286,4,33,20)
        ball(0,2.289,.957,.056,.065,.056,4,33)
        line([(0,2.302,.947,.027,33),(0,2.423,.894,.077,33),(0,2.42,.717,.067,33),
              (0,2.30,.636,.01,33)],5)
        ball(0,2.159,1.21,.052,.06,.018,4,33)
        for sign,i in ((-1,0),(1,1)):
            def leg(rows,colour):
                line([(sign*x,y,z,r,b+i) for x,y,z,r,b in rows],colour)
            leg([(.154,1.42,-.469,.133,2),(.174,1.205,-.478,.175,2),(.17,.949,-.531,.117,6),
                 (.142,.647,-.743,.082,10),(.121,.234,-.737,.05,17),(.124,.115,-.712,.073,17)],0)
            leg([(.151,1.447,.404,.122,15),(.17,1.182,.503,.156,23),(.164,.9,.452,.103,25),
                 (.13,.55,.43,.068,28),(.112,.2,.423,.051,31),(.115,.123,.45,.074,31)],1)
            for z,b in [(-.677,17),(.47,31)]:
                for offset in (-.037,.037):
                    ball(sign*.118+offset,.071,z,.044,.077,.114,2,b+i,8)
            ball(sign*.13,1.99,1.134,.057,.057,.047,2,33)
            ball(sign*.147,1.992,1.16,.038,.031,.032,6,33)
            ball(sign*.155,1.993,1.184,.021,.009,.021,9,33)
            line([(sign*.132,2.025,.98,.04,33),(sign*.296,1.978,.887,.068,33),
                  (sign*.381,1.899,.804,.01,33)],1,8)
            horn=[]
            for j in range(16):
                q=j/15
                horn.append((sign*(.129+.16*q),2.167+.251*sin(2.28*q),.954-.49*q,
                             (.081 if j%2 else .091)*(1-q)+.003,33))
            line(horn,11)
            line([(sign*.18,2.11,1.045,.021,33),(sign*.202,1.95,1.028,.023,33),
                  (sign*.03,1.77,.999,.017,33)],10,7)
            # Shoulder sash and medal ribbons.
            ball(sign*.252,1.265,.464,.085,.252,.185,12,12)
            for j in range(3):
                z=.368+j*.088
                ball(sign*.332,1.31,z,.014,.084,.034,[5,8,5][j],12,8)
                ball(sign*.335,1.235,z,.025,.047,.043,[4,13,4][j],12,10)
        line([(0,1.49,.699,.252,27),(0,1.552,.738,.244,27)],14,20)
        ball(0,1.467,.961,.061,.069,.048,4,27)
        ball(0,1.428,.966,.084,.024,.06,4,27)
        return self

    def export(self,rig=None):
        rig=rig or (b'bigcat04b' if self.cam else b'stag01')
        header=bytearray(940)
        ident=pack('<12f',1,0,0,0,0,1,0,0,0,0,1,0)
        header[640:784]=ident*3
        pack_into('<32sH32s256s',header,48,b'default_dry',4,b'ulu_officer',ROOT.encode())
        pack_into('<iiIIIII',header,784,-1,-1,0,5,0,0,1)
        for channel,suffix in MAPS.items():
            header+=pack('<I256s',channel,(ROOT+suffix+'.dds').encode())
        header+=bytes(8)
        idx=pack('<%dH'%len(self.indices),*self.indices)
        end=len(header)+len(self.verts)
        pack_into('<6I6f',header,0,65,end+len(idx),len(header),len(self.verts)//36,end,len(self.indices),
                  -1,-.1,-2,1,5,3)
        return (pack('<4sII128s4If2I',b'RMV2',8,1,rig,1,len(self.verts),len(idx),168,10000.,0,0)
                +header+self.verts+idx)

MAPS={27:'coat',1:'normal',29:'roughness',11:'metal',3:'mask'}

def dds(name):
    dim=128
    raw=bytearray()
    for y in range(dim):
        for x in range(dim):
            index=(y//32)*4+x//32
            if name=='coat':
                shade=(x*17+(x+y//6)*47+y*3)%23-11
                rgb=[max(0,min(255,v+shade)) for v in PALETTE[index]]
            elif name=='normal':
                rgb=(128,128,255)
            elif name=='metal':
                rgb=(174,154,115) if index in (3,4,7,13) else (34,34,34)
            elif name=='roughness':
                rgb=(215,98,255) if index in (3,4,7,13) else (0,185,255)
            else:
                rgb=(0,0,0)
            raw+=bytes((*rgb,128 if name=='normal' else 255))
    return b'DDS '+pack('<31I',124,0x100f,dim,dim,4*dim,0,1,*([0]*11),
                        32,65,0,32,255,65280,16711680,4278190080,4096,0,0,0,0)+raw

@lru_cache
def files():
    from locations import GOAT
    result=[]
    for campaign in (False,True):
        key=GOAT+('_campaign' if campaign else '')
        file=ROOT+key
        result.append((file+'.rigid_model_v2',Mesh(campaign).goat().export()))
        result.append((file+'.wsmodel',(
            f'<model version="1"><geometry>{file}.rigid_model_v2</geometry><materials>'
            f'<material part_index="0" lod_index="0">{ROOT}officer.xml.material</material></materials></model>').encode()))
        result.append((f'variantmeshes/variantmeshdefinitions/{key}.variantmeshdefinition',
            f'<VARIANT_MESH><SLOT name="body"><VARIANT_MESH model="{file}.wsmodel"/></SLOT></VARIANT_MESH>'.encode()))
    slots={'base_colour':'coat','mask':'mask','material_map':'roughness','normal':'normal','specular':'metal'}
    texture=''.join(f'<texture><slot>s_{s}</slot><source>{ROOT}{v}.dds</source></texture>' for s,v in slots.items())
    texture+='<texture><slot>s_blood_map</slot><source>commontextures/bloodmap.dds</source></texture>'
    result.append((ROOT+'officer.xml.material',(
        '<material><name>ulu_officer.xml</name><shader>shaders/weighted4_character.xml.shader</shader>'
        f'<sort_override>255</sort_override><textures>{texture}</textures></material>').encode()))
    result.extend((ROOT+k+'.dds',dds(k)) for k in MAPS.values())
    return result

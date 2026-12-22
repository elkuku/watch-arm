import math,random,struct,base64
import numpy as np
ux,uz=0.74396,0.66822
def pt(u,v): return (u*ux-v*uz, u*uz+v*ux)
rnd=random.Random(11)
n=20; GAP=0.25; T=10; LIP=7
def e(a,A,B,p=2.4):
    c,s=math.cos(a),math.sin(a); return (abs(c/A)**p+abs(s/B)**p)**(-1/p)
ang=[2*math.pi*(i+rnd.uniform(-.2,.2))/n for i in range(n)]
hr=[e(a,78,65)+rnd.uniform(-2.5,2.5) for a in ang]
P=lambda a,r:pt(r*math.cos(a),r*math.sin(a))
front=[tuple(round(c,2) for c in P(a,r)) for a,r in zip(ang,hr)]
back=[tuple(round(c,2) for c in P(a,r-LIP)) for a,r in zip(ang,hr)]
# rim: 2 stations per polygon side
st=[]
for i in range(n):
    for f in (0,rnd.uniform(.35,.65)):
        st.append((i,f))
def lerp(L,i,f):
    p,q=L[i],L[(i+1)%n]; return (p[0]*(1-f)+q[0]*f,p[1]*(1-f)+q[1]*f)
def out(p,d):
    r=math.hypot(*p); return (p[0]*(r+d)/r,p[1]*(r+d)/r)
rings=[[] for _ in range(8)]
for k,(i,f) in enumerate(st):
    b=out(lerp(back,i,f),GAP*1.3); fr=out(lerp(front,i,f),GAP*1.3)
    peak=(k%2==0)
    h=rnd.uniform(25,33) if peak else rnd.uniform(19,24)
    lean=rnd.uniform(4,7) if peak else rnd.uniform(1.5,4)
    th=rnd.uniform(3.2,5)
    a=math.atan2(fr[1],fr[0]); u=math.atan2(-fr[0]*uz+fr[1]*ux,fr[0]*ux+fr[1]*uz)
    ro=min(e(u,110,99)+(rnd.uniform(0,5) if rnd.random()<.45 else rnd.uniform(-8,-3)),113)
    rf=math.hypot(*fr)
    ro=max(ro,rf+lean+th+14)
    c=rf+lean
    seq=[(b,0),(fr,T),(out(fr,lean),h-.8),(out(fr,lean+1),h),(out(fr,lean+th),h-.6)]
    m=c+th+(ro-c-th)*rnd.uniform(.3,.5); mh=h*rnd.uniform(.32,.5)
    seq+=[(out(fr,m-rf),mh),(out(fr,ro-rf-.8),2.6),(out(fr,ro-rf),1.6)]
    for j,(p,z) in enumerate(seq): rings[j].append((p[0],-z,p[1]))
def blunt(R,amin):
    N=len(R)
    for _ in range(300):
        worst=0
        for k in range(N):
            A,B,C=np.array(R[k-1]),np.array(R[k]),np.array(R[(k+1)%N])
            d1,d2=(A-B)[[0,2]],(C-B)[[0,2]]
            a=math.degrees(math.acos(np.dot(d1,d2)/np.linalg.norm(d1)/np.linalg.norm(d2)))
            if a<amin:
                worst=1; m=(A+C)/2; t=B*.85+m*.15; R[k]=(t[0],B[1],t[2])
        if not worst: break
for j,amin in ((2,115),(3,115),(4,115),(6,105),(7,105)): blunt(rings[j],amin)
rings.append([(p[0],0,p[2]) for p in rings[7]])
N=len(st); R=[np.array(r) for r in rings]; tri=[]
m=len(R)
for j in range(m):
    A,B=R[j],R[(j+1)%m]
    for k in range(N):
        q=(k+1)%N
        a,b,c,d=A[k],A[q],B[q],B[k]
        # shorter diagonal
        if np.linalg.norm(a-c)<np.linalg.norm(b-d): tri+=[(a,b,c),(a,c,d)]
        else: tri+=[(a,b,d),(b,c,d)]
tri=np.array(tri)
vol=np.einsum('ij,ij->i',tri[:,0],np.cross(tri[:,1],tri[:,2])).sum()/6
if vol<0: tri=tri[:,::-1]
print('volume cm3',abs(vol)/1000,'box',tri.min((0,1)),tri.max((0,1)))
buf=b'\0'*80+struct.pack('<I',len(tri))
for t in tri:
    nn=np.cross(t[1]-t[0],t[2]-t[0]); nn=nn/np.linalg.norm(nn)
    buf+=struct.pack('<12fH',*nn,*t.ravel(),0)
open('../broken_rim.stl.txt','w').write(base64.b64encode(buf).decode())
f=lambda L:', '.join('[%g, %g]'%p for p in L)
scr=[pt(u,v) for u,v in((49,38),(-52,35),(50,-39),(-37,-45))]
open('../plate.part.txt','w').write(f'''partdown 2
part "Wall plate" {{
  // Dark floor of the hole, with the post that carries the arm. Its sloped edge clamps the broken rim to the wall.
  material "PLA"
  color "#57514b"
  made by print(walls: 6, infill: 60)
  param thick: length = {T} in {T}..{T} "Plate thickness, matched to the rim"
  param screw_d: length = 4.5 in 3.5..6 "Wall screw hole"
  param head_d: length = 12 in 8..14 "Wall screw head recess"
  let seat_x = -6
  let seat_z = -6

  // Irregular outline, wider at the front than at the wall. The rim is made to match it.
  sketch at_wall on xz {{ outline = polygon([{f(back)}]) }}
  sketch at_front on xz(thick) {{ outline = polygon([{f(front)}]) }}
  plate = loft([at_wall, at_front])

  // Post that runs up inside the arm
  boss = import("boss.part", origin: [-seat_x, thick, -seat_z])

  // Four screws into the wall, heads sunk below the floor, just outside the arm
  wall_screws = hole(plate.end, at: [{f(scr)}], d: screw_d, counterbore_d: head_d, counterbore_depth: 3.5)

  // Pilot for the 5 x 50 mm wood screw that holds the arm
  frame arm_seat = place(origin: [seat_x, -thick, seat_z], z: [0.55667, -0.66341, 0.50000], x: [0.42027, -0.29428, -0.85836])
  sketch pilot_plan on arm_seat {{ outline = circle(d: 3.8) }}
  arm_pilot = cut(pilot_plan, depth: 34, from: -62)

  frame wall_center = place(origin: [0, 0, 0], z: [0, -1, 0], x: [1, 0, 0])
  frame print_bed = place(plate.start, at: [0, 0])
}}
''')
open('../broken_rim.part.txt','w').write('''partdown 2
part "Broken wall rim" {
  // Ring of cracked plaster round the hole. The plate's sloped edge holds it to the wall, so it needs no glue.
  // why: every broken edge is at least 3 mm wide with a small bevel, so none is sharp to touch
  material "PLA"
  color "#efece5"
  made by print(walls: 3, infill: 10)
  // rough: fixed shape made for the plate's outline; it does not follow the plate's sizes
  rim = import("broken_rim.stl")
  frame wall_center = place(origin: [0, 0, 0], z: [0, -1, 0], x: [1, 0, 0])
  frame print_bed = place(origin: [0, 0, 0], z: [0, 1, 0], x: [1, 0, 0])
}
''')

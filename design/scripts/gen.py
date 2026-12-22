import math,json
S=math.sin;C=math.cos;D=math.pi/180
def r(p): return [round(v,1) for v in p]
def dirv(a,b): # a flex to palm (+y), b lean +x
    return (C(a*D)*S(b*D), S(a*D), C(a*D)*C(b*D))
F={ # base, lean, flex, lengths, dia scale
'index': ((-29,-3,86),-7,(2,9,16),(44,25,20),1.0),
'middle':((-9.5,-5,90),-1.5,(5,15,24),(48,29,20),1.02),
'ring':  ((10.5,-3.5,87),3,(13,29,39),(44,27,20),0.95),
'pinky': ((28.5,0,80),8,(15,32,42),(35,20,18),0.82)}
fing=[];det=[]
for n,(p,b,fl,L,s) in F.items():
    pts=[p];d=[dirv(a,b) for a in fl]
    q=p
    J=[p]
    for i in range(3):
        l=L[i]-(5.5*s if i==2 else 0)
        q=tuple(q[k]+d[i][k]*l for k in range(3)); J.append(q)
    def mix(i,t): return tuple(J[i][k]*(1-t)+J[i+1][k]*t for k in range(3))
    P=[J[0],mix(0,.5),J[1],mix(1,.5),J[2],mix(2,.55),J[3]]
    dd=[(19,19.5,19),(17.6,18,17.5),(17.8,17,17),(15.8,15,15),(15.6,13.8,14),(15,13,13),(11.5,10,11)]
    fing.append(f"    // {n} finger\n    limb({[r(x) for x in P]}, d: {[[round(v*s,1) for v in x] for x in dd]}, blend: 4),")
    # dorsal normal of segment i
    def nor(a): return (S(a*D)*S(b*D)*1.0, -C(a*D), S(a*D)*C(b*D))
    # knuckle bulge at PIP
    m=(fl[0]+fl[1])/2; N=nor(m)
    c=tuple(J[1][k]+N[k]*8*s for k in range(3))
    det.append(f"    raise(ball({r(c)}, d: [{12*s:.1f}, 9, {13*s:.1f}]), by: 0.8, blend: 7),")
    # wrinkles at PIP: three short arcs; DIP: two
    u=dirv(m,b); x=(C(b*D),0,-S(b*D))
    def arc(J0,N,u,off,w,h,by,bow):
        pp=[]
        for t in (-1,-.5,0,.5,1):
            e=tuple(J0[k]+x[k]*t*w+u[k]*(off+bow*(1-t*t))+N[k]*(h-(1-math.sqrt(max(0,1-(t*w/(9*s))**2)))*8*s) for k in range(3)); pp.append(r(e))
        return f"    raise(limb({pp}, d: [0.8, 1.3, 1.5, 1.3, 0.8]), by: {by}, blend: 0.9),"
    for off,bow in ((-4.2,-1.4),(-1.6,-.6),(1.4,.8),(4.2,1.6)):
        det.append(arc(J[1],N,u,off*s,5.6*s,8.9*s,-0.32,bow))
    m2=(fl[1]+fl[2])/2;N2=nor(m2);u2=dirv(m2,b)
    for off,bow in ((-1.5,-.7),(1.3,.7)):
        det.append(arc(J[2],N2,u2,off*s,4.8*s,7*s,-0.28,bow))
    # nail
    N3=nor(fl[2]);u3=d[2]
    c=tuple(J[3][k]+N3[k]*5.6*s-u3[k]*1.2*s for k in range(3))
    t=f"turn: [{-fl[2]} deg, {b} deg, 0]"
    det.append(f"    raise(ball({r(c)}, d: [{12.6*s:.1f}, 7, {14.6*s:.1f}], {t}), by: -0.55, blend: 0.8),")
    det.append(f"    raise(ball({r(c)}, d: [{10.8*s:.1f}, 7, {13*s:.1f}], {t}), by: 0.6, blend: 0.5),")
    # finger creases on the palm side
    for i,h in ((1,8.6),(2,7)):
        NN=N if i==1 else N2; uu=u if i==1 else u2
        cc=tuple(J[i][k]-NN[k]*h*s for k in range(3))
        a=[r(tuple(cc[k]+x[k]*t*5.5*s+NN[k]*abs(t)*2.2 for k in range(3))) for t in (-1,0,1)]
        det.append(f"    raise(limb({a}, d: [1, 1.8, 1]), by: -0.5, blend: 1),")
fing="\n".join(fing);det="\n".join(det)
T=open('hand.tpl').read()
import re
out=T.replace('@FINGERS@',fing).replace('@DETAIL@',det)
open('../hand.part.txt','w').write(out)

import math, random, json, sys
from PIL import Image, ImageDraw
W_ROAD=58
def fillet(V):
    # V: list of (x,y,r) closed; returns polyline points (step ~2)
    n=len(V);out=[]
    for i in range(n):
        A=V[i-1];B=V[i];Cn=V[(i+1)%n]
        d1=(B[0]-A[0],B[1]-A[1]);d2=(Cn[0]-B[0],Cn[1]-B[1])
        l1=math.hypot(*d1);l2=math.hypot(*d2)
        u1=(d1[0]/l1,d1[1]/l1);u2=(d2[0]/l2,d2[1]/l2)
        cr=u1[0]*u2[1]-u1[1]*u2[0];dot=max(-1,min(1,u1[0]*u2[0]+u1[1]*u2[1]))
        th=math.acos(dot)
        r=B[2]
        if th<1e-3 or r<=0: out.append((B[0],B[1]));continue
        t=r*math.tan(th/2);tmax=0.49*min(l1,l2)
        if t>tmax: t=tmax;r=t/math.tan(th/2)
        P1=(B[0]-u1[0]*t,B[1]-u1[1]*t)
        nrm=(-u1[1],u1[0]) if cr<0 else (u1[1],-u1[0])
        # center
        Cc=(P1[0]-nrm[0]*r,P1[1]-nrm[1]*r) if False else None
        # simpler: sample arc via rotating direction
        steps=max(2,int(r*th/3))
        x,y=P1;h=math.atan2(u1[1],u1[0]);sgn=1 if cr>0 else -1
        out.append((x,y))
        for k in range(steps):
            h2=h+sgn*th/steps;hm=h+sgn*th/steps/2;seg=r*th/steps
            x+=math.cos(hm)*seg;y+=math.sin(hm)*seg;h=h2;out.append((x,y))
    return out
def resample(P,ds=4):
    P=P+[P[0]];out=[P[0]];need=ds
    for i in range(1,len(P)):
        a=P[i-1];b=P[i];seg=math.dist(a,b);pos=0
        while seg-pos>=need:
            pos+=need;t=pos/seg;out.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t));need=ds
        need-=seg-pos
    return out
def check(V):
    P=resample(fillet(V));m=len(P)
    L=m*4;worst=1e9
    for i in range(0,m,3):
        for j in range(i+1,m,3):
            arc=min(j-i,m-(j-i))*4
            if arc<180:continue
            d=math.dist(P[i],P[j])
            if d<worst:worst=d
    # curvature min radius
    minr=1e9
    for i in range(m):
        a=P[i-3];b=P[i];c=P[(i+3)%m]
        t1=(b[0]-a[0],b[1]-a[1]);t2=(c[0]-b[0],c[1]-b[1])
        ang=abs(math.atan2(t1[0]*t2[1]-t1[1]*t2[0],t1[0]*t2[0]+t1[1]*t2[1]))
        if ang>1e-4: minr=min(minr,12/ang)
    xs=[p[0] for p in P];ys=[p[1] for p in P]
    inb=min(xs)>=35 and max(xs)<=565 and min(ys)>=35 and max(ys)<=865
    return P,worst,minr,L,inb
def gen(seed):
    R=random.Random(seed);n=R.randint(7,11)
    angs=sorted(R.uniform(0,2*math.pi) for _ in range(n))
    # enforce spacing
    pts=[]
    for a in angs:
        rr=R.uniform(.6,1.0)
        pts.append([math.cos(a)*rr,math.sin(a)*rr])
    # concave pushes
    for _ in range(R.randint(1,2)):
        k=R.randrange(n);pts[k][0]*=R.uniform(.25,.55);pts[k][1]*=R.uniform(.25,.55)
    # orient clockwise on screen (y down): angles increasing = clockwise visually
    sx=R.uniform(230,260);sy=R.uniform(360,400)
    V=[[300+p[0]*sx,450+p[1]*sy] for p in pts]
    # fit
    xs=[v[0] for v in V];ys=[v[1] for v in V];s=min(470/(max(xs)-min(xs)),770/(max(ys)-min(ys)))
    cx=(max(xs)+min(xs))/2;cy=(max(ys)+min(ys))/2
    V=[[300+(v[0]-cx)*s,450+(v[1]-cy)*s] for v in V]
    radii=[30,40,55,70,90,120,160]
    V=[(v[0],v[1],R.choice(radii)) for v in V]
    # chicane on a long edge
    n=len(V);edges=sorted(range(n),key=lambda i:-math.dist(V[i][:2],V[(i+1)%n][:2]))
    main=edges[0]
    VV=list(V)
    if R.random()<.7 and len(edges)>1:
        e=edges[1];a=V[e];b=V[(e+1)%n];L=math.dist(a[:2],b[:2])
        if L>250:
            ux=(b[0]-a[0])/L;uy=(b[1]-a[1])/L;nx,ny=-uy,ux;o=R.choice([-1,1])*22
            m1=(a[0]+ux*(L/2-35)+nx*o,a[1]+uy*(L/2-35)+ny*o,30);m2=(a[0]+ux*(L/2+35)-nx*0,a[1]+uy*(L/2+35)-ny*0,30)
            VV=V[:e+1]+[m1,m2]+V[e+1:]
            if e<main: main+=2
    # start in middle of main straight
    a=VV[main];b=VV[(main+1)%len(VV)]
    st=((a[0]+b[0])/2,(a[1]+b[1])/2,0)
    VV=VV[main+1:]+VV[:main+1]
    VV=[st]+VV
    return [(round(x,1),round(y,1),r) for x,y,r in VV]
good=[]
for seed in range(int(sys.argv[1]),int(sys.argv[2])):
    V=gen(seed)
    try:P,worst,minr,L,inb=check(V)
    except Exception as e:continue
    if worst>=W_ROAD+36 and minr>=30 and inb and 1900<=L<=2900:
        good.append((seed,V,worst,minr,L,P))
print(len(good))
ims=[]
for seed,V,worst,minr,L,P in good[:40]:
    im=Image.new('RGB',(600,900),'#dde');d=ImageDraw.Draw(im);d.line(P+[P[0]],fill='#333',width=W_ROAD,joint='curve')
    d.ellipse([P[0][0]-9,P[0][1]-9,P[0][0]+9,P[0][1]+9],fill='lime')
    im=im.resize((150,225));d=ImageDraw.Draw(im);d.text((3,3),f"{seed} g{worst:.0f} r{minr:.0f}",fill='red')
    ims.append(im)
cols=10;o=Image.new('RGB',(150*cols,225*((len(ims)+cols-1)//cols)),'white')
for i,im in enumerate(ims):o.paste(im,((i%cols)*150,(i//cols)*225))
o.save('g.png')
json.dump({str(g[0]):g[1] for g in good},open('good.json','w'))

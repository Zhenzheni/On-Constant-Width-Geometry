"""Figures for the single-parent geometry (December 2026). Run from anywhere:  python3 figures/make_figures.py
Unit balls (radius s = 1) on the vertices of a regular tetrahedron of edge s. Cross-section plane = through vertices A and B,
the centroid and the midpoint of the opposite edge."""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Arc, Wedge
out=os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,"figure.dpi":110,"savefig.dpi":220,"font.family":"DejaVu Sans"})
HEART_L,HEART_D="#f9dbe8","#c2185b"; SKIN="#b9803f"; MEMB="#d32f2f"; UNION="#ececec"; SKEL="#222222"
c=1/(2*np.sqrt(2)); R=np.sqrt(6)/4; S3=np.sqrt(3)
A=np.array([c,.5]); B=np.array([c,-.5]); M=np.array([-c,0.])
def reach(phi):
    u=np.array([np.cos(phi),np.sin(phi)]); r=lambda p:p+np.sqrt(p*p-R*R+1)
    return np.array([r(A@u),r(B@u),r(M@u),r(M@u)])
PH=np.linspace(0,2*np.pi,3601); RH=np.array([reach(p).min() for p in PH]); RU=np.array([reach(p).max() for p in PH])
def save(fig,name):
    for ext in ("png","svg"): fig.savefig(os.path.join(out,f"{name}.{ext}"),bbox_inches="tight",facecolor="white")
    plt.close(fig)
def classify(P):
    """exposed (membrane) or buried (skin) for points on each section circle"""
    x,y=P
    dA=np.hypot(x-A[0],y-A[1]); dB=np.hypot(x-B[0],y-B[1]); dC=np.sqrt((x-M[0])**2+y**2+.25)
    return dA,dB,dC
def parent_axes(ax,lim=1.75,ylo=None):
    ax.set_aspect("equal"); ax.set_xlim(-lim,lim); ax.set_ylim(-(ylo or lim),lim); ax.axis("off")
    ax.fill(RU*np.cos(PH),RU*np.sin(PH),color=UNION,zorder=1,lw=0)
    ax.fill(RH*np.cos(PH),RH*np.sin(PH),color=HEART_L,zorder=2,lw=0)
def layer_lines(ax):
    t=np.linspace(0,2*np.pi,4000)
    for name,ctr,rad in (("A",A,1.0),("B",B,1.0),("M",M,S3/2)):
        x=ctr[0]+rad*np.cos(t); y=ctr[1]+rad*np.sin(t); dA,dB,dC=classify((x,y))
        eps=1e-9
        if name=="A": buried=(dB<1-eps)|(dC<1-eps)
        elif name=="B": buried=(dA<1-eps)|(dC<1-eps)
        else: buried=(dA<1-eps)|(dB<1-eps)
        for mask,col,ls,lw,z in ((~buried,MEMB,"-",2.4,5),(buried,SKIN,(0,(4,2.5)),1.8,4)):
            xx=np.where(mask,x,np.nan); yy=np.where(mask,y,np.nan); ax.plot(xx,yy,color=col,ls=ls,lw=lw,zorder=z,solid_capstyle="round")
    ax.plot(RH*np.cos(PH),RH*np.sin(PH),color=HEART_D,lw=2.2,zorder=6)

# ---------- 1. layers of one parent
fig,ax=plt.subplots(figsize=(7.2,7.2)); parent_axes(ax,ylo=2.1); layer_lines(ax)
ax.add_patch(Polygon([A,B,M],closed=True,fill=False,ec=SKEL,lw=1.1,ls=(0,(1,2)),zorder=7))
ax.plot(0,0,"o",color=SKEL,ms=4,zorder=8)
for P,t,dx,dy in ((A,"A",.05,.04),(B,"B",.05,-.11)): ax.plot(*P,"o",color=SKEL,ms=4,zorder=8); ax.text(P[0]+dx,P[1]+dy,"vertex "+t,fontsize=9,zorder=8)
def callout(txt,xy,xytext,col,ha="left"):
    ax.annotate(txt,xy=xy,xytext=xytext,fontsize=11,color=col,ha=ha,va="center",arrowprops=dict(arrowstyle="-|>",color=col,lw=1.3,shrinkA=2,shrinkB=2),zorder=9)
callout("membrane\nouter edge of the union",(1.17*np.cos(np.radians(40)),1.17*np.sin(np.radians(40)))*1 if False else (RU[np.argmin(abs(PH-np.radians(300)))]*np.cos(np.radians(300)),RU[np.argmin(abs(PH-np.radians(300)))]*np.sin(np.radians(300))),(0.35,-1.88),MEMB)
callout("skin\nburied parts of each ball's surface",(0.96,0.30),(1.0,1.05),SKIN)
callout("heart\noverlap of all four balls",(-0.22,0.28),(-1.72,1.35),HEART_D)
callout("skeleton\nflat tetrahedron",(-0.1,-0.14),(-1.72,-1.35),SKEL)
ax.set_title("One parent in cross-section: membrane, skin and heart",fontsize=13,pad=6)
ax.text(0,-2.08,"Slice through vertices A, B, the centroid and the midpoint of the opposite edge. Edge s = 1.",ha="center",va="bottom",fontsize=9,color="#555")
save(fig,"fig_parent_layers")

# ---------- 2. concentric spheres
sph=[("inscribed sphere of the flat tetrahedron",np.sqrt(6)/12,"√6/12","#7e57c2"),
     ("edge-touching sphere",1/(2*np.sqrt(2)),"√2/4","#00897b"),
     ("fifth sphere (largest inside the heart)",1-R,"1 − √6/4","#e64a19"),
     ("sphere through the heart's edge arcs",S3/2-np.sqrt(2)/4,"√3/2 − √2/4","#f9a825"),
     ("sphere through the four vertices",R,"√6/4","#1e88e5"),
     ("largest sphere inside the union",5*np.sqrt(6)/12,"5√6/12","#d81b60")]
fig,(ax,ax2)=plt.subplots(1,2,figsize=(11.5,6),gridspec_kw={"width_ratios":[1.25,1]})
parent_axes(ax); ax.plot(RH*np.cos(PH),RH*np.sin(PH),color=HEART_D,lw=1.4,zorder=3)
ax.plot(RU*np.cos(PH),RU*np.sin(PH),color=MEMB,lw=1.6,zorder=3)
for n,r,f,col in sph: ax.add_patch(Circle((0,0),r,fill=False,ec=col,lw=2,zorder=5))
ax.plot(0,0,"o",color=SKEL,ms=4,zorder=8)
ax.set_title("Spheres about the centroid",fontsize=13)
ax2.axis("off"); ax2.set_xlim(0,1); ax2.set_ylim(0,1)
ax2.text(0,1.0,"radius (in units of s)",fontsize=10,color="#555",va="top")
for i,(n,r,f,col) in enumerate(sph):
    y=0.90-i*0.145; ax2.add_patch(Circle((0.035,y-0.012),0.022,color=col,transform=ax2.transAxes,clip_on=False))
    ax2.text(0.09,y,f"{r:.4f}   {f}",fontsize=12,va="center",fontweight="bold"); ax2.text(0.09,y-0.045,n,fontsize=10,va="center",color="#444")
ax2.text(0,0.03,"Red: union boundary.  Pink: heart boundary.\nThe fifth sphere touches the heart only along the four face directions.",fontsize=9,color="#555",va="bottom")
save(fig,"fig_spheres_in_parent")

# ---------- 3. radial reach
fig,(a1,a2)=plt.subplots(2,1,figsize=(9,7.2),sharex=True)
deg=np.degrees(PH)
for a,Y,col,lines,ttl in ((a1,RH,HEART_D,[(1-R,"face  1 − √6/4 = 0.3876"),(S3/2-np.sqrt(2)/4,"edge  √3/2 − √2/4 = 0.5125"),(R,"vertex  √6/4 = 0.6124")],"Heart: distance from the centroid to its boundary"),
                          (a2,RU,MEMB,[(5*np.sqrt(6)/12,"face  5√6/12 = 1.0206"),(1.2196,"edge  = 1.2196"),(R+1,"vertex  1 + √6/4 = 1.6124")],"Union (membrane): distance from the centroid to its edge")):
    a.plot(deg,Y,color=col,lw=2.2)
    for v,t in lines: a.axhline(v,color="#999",lw=.8,ls="--"); a.text(361,v,t,va="center",fontsize=9.5,color="#444")
    a.set_ylabel("radius (s)"); a.set_title(ttl,fontsize=11.5,loc="left"); a.set_xlim(0,360)
ang_face=np.degrees(np.arctan2(-A[1],-A[0]))%360; ang_A=np.degrees(np.arctan2(A[1],A[0]))%360
a2.set_xlabel("direction in the slice, measured from the edge-midpoint axis"); a2.set_xticks([0,ang_A,ang_face,180,360-ang_face,360-ang_A,360]); a2.set_xticklabels(["edge\n0°",f"vertex A\n{ang_A:.0f}°",f"face\n{ang_face:.0f}°","edge\n180°",f"face\n{360-ang_face:.0f}°",f"vertex B\n{360-ang_A:.0f}°","edge\n360°"],fontsize=9)
for a in (a1,a2):
    for v,l in ((0,"edge"),(180,"edge"),(ang_A,"vertex"),(360-ang_A,"vertex"),(ang_face,"face"),(360-ang_face,"face")):
        a.axvline(v,color="#ccc",lw=.6,zorder=0)
fig.subplots_adjust(right=0.76,hspace=0.25)
save(fig,"fig_radial_reach")

# ---------- 4. fifth sphere vs n
ns=np.arange(3,28,2); rr=[]
for n in ns:
    k=(n-1)//2; rho=1/(2*np.sin(np.pi*k/n)); h=np.sqrt(1-rho**2); rr.append(1-1/(2*h))
fig,ax=plt.subplots(figsize=(7.4,4.6)); ax.plot(ns,rr,"o-",color="#e64a19",lw=2)
ax.axhline(1-1/np.sqrt(3),color="#888",ls="--",lw=1); ax.text(27.3,1-1/np.sqrt(3)+.0015,"limit 1 − 1/√3 = 0.4226",ha="right",fontsize=9.5,color="#444")
for n,r in zip(ns[:4],rr[:4]): ax.annotate(f"n = {n}: {r:.4f}",(n,r),textcoords="offset points",xytext=(8,-14),fontsize=9.5)
ax.set_xlabel("corners of the Reuleaux polygon, n"); ax.set_ylabel("fifth sphere radius (s)"); ax.set_ylim(0.38,0.435)
ax.set_title("Fifth sphere of the n-gon unit:  r = s (1 − 1/(2h)),  h = apex height",fontsize=11.5,loc="left")
save(fig,"fig_fifth_sphere_ngon")

# ---------- 5. soap-bubble angles
fig,(ax,bx)=plt.subplots(1,2,figsize=(11.5,5),gridspec_kw={"width_ratios":[1,1.05]})
ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(-1.75,1.75); ax.set_ylim(-1.55,1.45)
t=np.linspace(0,2*np.pi,2000)
for cx in (-.5,.5):
    x=cx+np.cos(t); y=np.sin(t); inside=np.abs(x)<np.abs(cx*2-x*0)  # placeholder
for cx,side in ((-.5,-1),(.5,1)):
    x=cx+np.cos(t); y=np.sin(t); buried=(x*side<0)       # part of this sphere that lies past the wall = inside the other ball
    ax.plot(np.where(~buried,x,np.nan),np.where(~buried,y,np.nan),color=MEMB,lw=2.6)
    ax.plot(np.where(buried,x,np.nan),np.where(buried,y,np.nan),color=SKIN,lw=1.8,ls=(0,(4,2.5)))
ax.plot([0,0],[-np.sqrt(.75),np.sqrt(.75)],color="#1565c0",lw=2.6)
ax.text(0.06,-0.3,"flat soap wall\n(bisector plane)",color="#1565c0",fontsize=10,va="center")
ax.text(-1.0,0.25,"bubble 1",ha="center",fontsize=11); ax.text(1.0,0.25,"bubble 2",ha="center",fontsize=11)
P=np.array([0,np.sqrt(.75)])
for t1,t2 in ((38,142),(158,262),(278,382)): ax.add_patch(Arc(P,.5,.5,theta1=t1,theta2=t2,color="#333",lw=1.1))
for ang in (90,210,330): ax.text(P[0]+.5*np.cos(np.radians(ang)),P[1]+.5*np.sin(np.radians(ang)),"120°",ha="center",va="center",fontsize=10.5)
ax.plot(*P,"o",color="#333",ms=4)
ax.set_title("Two balls with centres one radius apart\nmeet like an equal double bubble",fontsize=11.5)
ax.text(0,-1.28,"Membranes (red) meet at 120°; the flat wall meets each at 120°.\nBuried sphere sheets (tan, dashed) are the model's skin.",ha="center",va="top",fontsize=9,color="#555")
d=np.linspace(.4,1.95,300); ang=180-np.degrees(np.arccos(1-d**2/2))
bx.plot(d,ang,color="#333",lw=2)
for dv,lab in ((1,"d = s\n120°"),(np.sqrt(2),"d = √2 s\n90°"),(np.sqrt(3),"d = √3 s\n60°")):
    av=180-np.degrees(np.arccos(1-dv**2/2)); bx.plot(dv,av,"o",color=MEMB,ms=7); bx.annotate(lab,(dv,av),textcoords="offset points",xytext=(10,8),fontsize=10)
bx.axhline(120,color="#999",lw=.8,ls="--"); bx.text(.42,121.5,"Plateau's 120°",fontsize=9.5,color="#555")
bx.set_xlabel("centre spacing d (in units of the ball radius s)"); bx.set_ylabel("angle between the two exposed membranes")
bx.set_title("The 120° holds only at d = s",fontsize=11.5); bx.set_ylim(40,150); fig.subplots_adjust(wspace=.3)
save(fig,"fig_soap_angles")

# ---------- 6. layer numbers
fig,(a,b)=plt.subplots(1,2,figsize=(10.8,4.4),gridspec_kw={"width_ratios":[1.2,1]})
vol=[("depth 4  (heart)",0.4233,HEART_D),("depth 3",0.9968,"#e8a0bd"),("depth 2",2.3187,"#d9b99a"),("depth 1",7.4251,"#bdbdbd")]
for i,(n,v,col) in enumerate(vol): a.barh(i,v,color=col); a.text(v+.1,i,f"{v:.2f}",va="center",fontsize=10)
a.set_yticks(range(4)); a.set_yticklabels([v[0] for v in vol]); a.invert_yaxis(); a.set_xlabel("volume (s³), sampled"); a.set_xlim(0,8.8)
a.set_title("Volume by overlap depth (union = 11.16 s³)",fontsize=11.5,loc="left")
mem,skin,hb=25.87,24.39,2.98
b.bar(0,mem,color=MEMB,width=.55); b.bar(1,skin-hb,color=SKIN,width=.55); b.bar(1,hb,bottom=skin-hb,color=HEART_D,width=.55)
b.text(0,mem+.5,f"{mem:.2f}",ha="center"); b.text(1,skin+.5,f"{skin:.2f}",ha="center"); b.text(1,skin-hb/2,"",ha="center")
b.set_xticks([0,1]); b.set_xticklabels(["membrane\n(exposed)","skin\n(buried)"]); b.set_ylabel("area (s²), four balls"); b.set_ylim(0,31)
b.annotate(f"{hb:.2f} s² of the skin\nbounds the heart",(1.0,skin-hb/2),xytext=(1.45,12),fontsize=9.5,color=HEART_D,arrowprops=dict(arrowstyle="-|>",color=HEART_D),va="center")
b.set_xlim(-.6,2.3); b.set_title("Surface of the four balls",fontsize=11.5,loc="left")
fig.subplots_adjust(wspace=.35)
save(fig,"fig_layer_numbers")
print("done")

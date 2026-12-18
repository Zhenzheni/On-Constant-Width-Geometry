"""Construction figures: the Reuleaux triangle, the three circles, and the lift to 3D. Edge s = 1.  python3 figures/make_construction_figures.py"""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
out=os.path.dirname(os.path.abspath(__file__))
plt.rcParams.update({"font.size":11,"figure.dpi":110,"savefig.dpi":220,"font.family":"DejaVu Sans"})
HEART_L,HEART_D="#f9dbe8","#c2185b"; SKIN="#b9803f"; MEMB="#d32f2f"; UNION="#ececec"; SKEL="#222222"
CA,CB,CC="#7e57c2","#00897b","#e64a19"
S3=np.sqrt(3); H=np.sqrt(2/3)
A=np.array([-.5,0.]); B=np.array([.5,0.]); C=np.array([0.,S3/2]); G2=(A+B+C)/3
PH=np.linspace(0,2*np.pi,3601)
def reach2(phi):
    u=np.array([np.cos(phi),np.sin(phi)]); r=[]
    for P in (A,B,C):
        p=(P-G2)@u; r.append(p+np.sqrt(p*p-1/3+1))
    return np.array(r)
RT=np.array([reach2(p).min() for p in PH]); UN=np.array([reach2(p).max() for p in PH])
def save(fig,name):
    for ext in ("png","svg"): fig.savefig(os.path.join(out,f"{name}.{ext}"),bbox_inches="tight",facecolor="white")
    plt.close(fig)
def xy(r): return G2[0]+r*np.cos(PH),G2[1]+r*np.sin(PH)
def tri(ax,**k): ax.add_patch(Polygon([A,B,C],closed=True,fill=False,ec=SKEL,lw=1.3,zorder=7,**k))
def verts(ax,off=True):
    for P,t,dx,dy in ((A,"A",-.07,-.1),(B,"B",.03,-.1),(C,"C",.03,.04)): ax.plot(*P,"o",color=SKEL,ms=5,zorder=9); ax.text(P[0]+dx,P[1]+dy,t,fontsize=13,fontweight="bold",zorder=9)
def setup2(ax,xl=(-1.75,1.75),yl=(-1.35,1.95)): ax.set_aspect("equal"); ax.axis("off"); ax.set_xlim(*xl); ax.set_ylim(*yl)

# ---- panel 1: the Reuleaux triangle constructed
def p_rt(ax):
    setup2(ax,(-1.0,1.0),(-.55,1.2))
    ax.fill(*xy(RT),color=HEART_L,zorder=1)
    # arcs: arc AB centred on C, arc BC centred on A, arc CA centred on B
    for ctr,P,Q,col in ((C,A,B,CC),(A,B,C,CA),(B,C,A,CB)):
        a0=np.arctan2(*(P-ctr)[::-1]); a1=np.arctan2(*(Q-ctr)[::-1])
        d=(a1-a0+np.pi)%(2*np.pi)-np.pi; t=a0+np.linspace(0,d,200)
        ax.plot(ctr[0]+np.cos(t),ctr[1]+np.sin(t),color=col,lw=3,zorder=5,solid_capstyle="round")
        mid=a0+d/2; ax.plot([ctr[0],ctr[0]+np.cos(mid)],[ctr[1],ctr[1]+np.sin(mid)],color=col,lw=1,ls=(0,(2,2)),zorder=4)
    tri(ax); verts(ax)
    ax.text(.20,.50,"s",color=CC,fontsize=11); ax.text(-.12,-.43,"arc AB, centre C",color=CC,fontsize=9.5,ha="center")
    ax.text(.58,.60,"arc BC,\ncentre A",color=CA,fontsize=9.5); ax.text(-.95,.60,"arc CA,\ncentre B",color=CB,fontsize=9.5)
    ax.set_title("1  The Reuleaux triangle",fontsize=13)
# ---- panel 2: the three circles
def p_circles(ax):
    setup2(ax,(-1.7,1.7),(-2.05,2.0))
    ax.fill(*xy(UN),color=UNION,zorder=1); ax.fill(*xy(RT),color=HEART_L,zorder=2)
    t=np.linspace(0,2*np.pi,4000)
    for P,Q,R_ in ((A,B,C),(B,C,A),(C,A,B)):
        x=P[0]+np.cos(t); y=P[1]+np.sin(t)
        buried=(np.hypot(x-Q[0],y-Q[1])<1-1e-9)|(np.hypot(x-R_[0],y-R_[1])<1-1e-9)
        ax.plot(np.where(~buried,x,np.nan),np.where(~buried,y,np.nan),color=MEMB,lw=2.4,zorder=5)
        ax.plot(np.where(buried,x,np.nan),np.where(buried,y,np.nan),color=SKIN,lw=1.7,ls=(0,(4,2.5)),zorder=4)
    ax.plot(*xy(RT),color=HEART_D,lw=2.2,zorder=6); tri(ax); verts(ax)
    ax.add_patch(Circle(G2,S3/6,fill=False,ec="#555",lw=1,ls=":",zorder=8)); ax.text(G2[0],G2[1]-.02,"0.289",ha="center",va="center",fontsize=8.5,color="#555",zorder=9)
    ax.text(0,-1.22,"each circle has radius s and passes through the other two corners",ha="center",fontsize=9.5,color="#555")
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    ax.legend(handles=[Line2D([0],[0],color=MEMB,lw=2.4,label="membrane: outer edge of the union"),Line2D([0],[0],color=SKIN,lw=1.7,ls=(0,(4,2.5)),label="skin: buried parts of each circle"),Patch(fc=HEART_L,ec=HEART_D,label="heart: overlap of all three")],loc="lower center",bbox_to_anchor=(.5,0.0),frameon=False,fontsize=9.5)
    ax.set_title("2  The three circles",fontsize=13)
# ---- panel 3: lift to 3D
def p_lift(ax):
    G3=np.array([G2[0],G2[1],H/4]); Ap=np.r_[A,0]; Bp=np.r_[B,0]; Cp=np.r_[C,0]; D=np.r_[G2,H]; Z=np.r_[G2,-H]; V=np.array([Ap,Bp,Cp,D])
    # heart of the 3D body = overlap of four balls, mesh from the tetrahedron centroid
    th=np.linspace(0,np.pi,70); ph=np.linspace(0,2*np.pi,140); TH,PHg=np.meshgrid(th,ph)
    U=np.stack([np.sin(TH)*np.cos(PHg),np.sin(TH)*np.sin(PHg),np.cos(TH)],-1)
    r=np.full(TH.shape,9.)
    for v in V:
        p=U@(v-G3); r=np.minimum(r,p+np.sqrt(p*p-np.dot(v-G3,v-G3)+1))
    Sx=G3[0]+r*U[...,0]; Sy=G3[1]+r*U[...,1]; Sz=G3[2]+r*U[...,2]
    ax.plot_surface(Sx,Sy,Sz,color="#f4a6c6",alpha=.30,linewidth=0,antialiased=True,shade=True)
    ax.plot_wireframe(Sx,Sy,Sz,rstride=10,cstride=10,color=HEART_D,alpha=.18,lw=.5)
    # base plane: Reuleaux triangle and the three circles
    ax.add_collection3d(Poly3DCollection([np.c_[xy(RT)[0],xy(RT)[1],np.zeros_like(PH)]],facecolor=HEART_L,edgecolor=HEART_D,alpha=.85,lw=1.5))
    t=np.linspace(0,2*np.pi,400)
    for P in (A,B,C): ax.plot(P[0]+np.cos(t),P[1]+np.sin(t),0*t,color="#999",lw=.8)
    for a,b in ((0,1),(1,2),(2,0)): ax.plot(*zip(V[a],V[b]),color=SKEL,lw=1.6)
    for a in range(3): ax.plot(*zip(V[a],D),color=SKEL,lw=1.6)
    for a in range(3): ax.plot(*zip(V[a],Z),color="#888",lw=1,ls="--")
    ax.plot(*zip(D,Z),color="#888",lw=1,ls=":")
    for P,t_ in ((Ap,"A"),(Bp,"B"),(Cp,"C"),(D,"D  lift apex"),(Z,"Z  mirror")):
        ax.scatter(*P,color=SKEL,s=26,depthshade=False); ax.text(P[0]+.04,P[1]+.04,P[2]+.05,t_,fontsize=13,fontweight="bold")
    ax.set_xlim(-1.55,1.55); ax.set_ylim(-.65,2.45); ax.set_zlim(-1.55,1.55); ax.set_box_aspect((1,1,1),zoom=1.3); ax.view_init(elev=24,azim=-66)
    ax.set_axis_off(); ax.set_title("3  Lift to 3D: apex D, mirror Z,\nheart = overlap of the four balls",fontsize=13,pad=-2)
for name,fn,size,three in (("fig_construction_rt",p_rt,(5.6,5.2),False),("fig_construction_circles",p_circles,(6.2,6.4),False),("fig_construction_lift3d",p_lift,(6.4,6.6),True)):
    fig=plt.figure(figsize=size); ax=fig.add_subplot(111,projection="3d" if three else None); fn(ax); save(fig,name)
fig=plt.figure(figsize=(17,6.2))
a1=fig.add_subplot(131); a2=fig.add_subplot(132); a3=fig.add_subplot(133,projection="3d")
p_rt(a1); p_circles(a2); p_lift(a3); fig.subplots_adjust(wspace=.02,left=.01,right=.99)
fig.text(.5,.02,"Edge s = 1. Circles have radius s. D sits at height √(2/3) s above the centroid of ABC; Z is its mirror image below.",ha="center",fontsize=10,color="#555")
save(fig,"fig_construction_overview"); print("done")

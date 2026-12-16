// Deterministic, time-reversible pod model. No random numbers anywhere.
const D2R=Math.PI/180,S3=Math.sqrt(3);
function makeModel(o){
 const cfg=Object.assign({N:300,L:1.2,twist:136,tau:4,steps:40,vc:1.0,c0:0.7,kappa:0.15,g:0,eps:0.3,dt:0.02,escape:true},o);
 const L=cfg.L,h=Math.sqrt(1-L*L/3),p=L/(2*S3),R=L/S3,rho=R/2+1e-4,D=[0,0,h];
 const NORM=[150,270,30].map(a=>[Math.cos(a*D2R),Math.sin(a*D2R)]);
 const geo=al=>{const d=(240+al)*D2R,e=(150+al)*D2R;return {dx:Math.cos(d),dy:Math.sin(d),ex:Math.cos(e),ey:Math.sin(e)}};
 const planar=(u,al)=>{const q=geo(al);return [p*q.ex+(L/2)*u*q.dx,p*q.ey+(L/2)*u*q.dy,0]};
 const inside=r=>NORM.every(n=>r[0]*n[0]+r[1]*n[1]<=rho);
 const alpha=k=>k*cfg.twist;
 const fold=x=>{let y=((x+1)%4+4)%4;return y<=2?-1+y:3-y};
 const slope=x=>{let y=((x+1)%4+4)%4;return y<2?1:-1};
 const U=S=>fold(S.x),V=S=>slope(S.x)*S.vx;
 function initS(){const S=[];for(let i=0;i<cfg.N;i++){const f=(i*0.6180339887)%1;S.push({id:i,x:-1+2*(i+0.5)/cfg.N,vx:(i%2?1:-1)*(0.3+0.9*f)})}return S}
 const Epos=(e,s)=>[e.r[0]+e.w[0]*(s-e.t),e.r[1]+e.w[1]*(s-e.t),e.r[2]+e.w[2]*(s-e.t)];
 function accel(Si,al,Elist,s){ // force on one S star along the bar from E stars present at time s (one-way coupling)
  if(!cfg.g||!Elist.length)return 0;const q=geo(al),r=planar(fold(Si.x),al);let a=0;
  for(const e of Elist){if(e.t>=s-1e-9)continue;const re=Epos(e,s),dx=r[0]-re[0],dy=r[1]-re[1],dz=-re[2],d2=dx*dx+dy*dy+dz*dz+cfg.eps*cfg.eps;
   a+=cfg.g*(dx*q.dx+dy*q.dy)/Math.pow(d2,1.5)}
  return a*(2/L)*slope(Si.x)} // force along the bar, in u units, mapped to the unfolded coordinate
 function flight(S,al,Elist,sStart,dirSign){ // tau of velocity-Verlet; dirSign=+1 real time forward, -1 mirror times for full retrace
  const n=Math.round(cfg.tau/cfg.dt),dt=cfg.dt;
  for(const Si of S){let a=accel(Si,al,Elist,sStart);
   for(let m=0;m<n;m++){const s1=sStart+dirSign*(m+1)*dt;
    Si.x+=Si.vx*dt+0.5*a*dt*dt;
    const a2=accel(Si,al,Elist,s1);Si.vx+=0.5*(a+a2)*dt;a=a2}}}
 function escapeCheck(S,al,k,tNow,E){ // physics rule: outside the triangle and fast -> goes to E
  if(!cfg.escape)return;const q=geo(al),keep=[];
  for(const Si of S){const r=planar(U(Si),al),sv=V(Si);
   if(!inside(r)&&Math.abs(sv)>=cfg.vc){const dx=D[0]-r[0],dy=D[1]-r[1],dz=D[2]-r[2],len=Math.hypot(dx,dy,dz);
    const w=[cfg.c0*dx/len+cfg.kappa*sv*q.dx,cfg.c0*dy/len+cfg.kappa*sv*q.dy,cfg.c0*dz/len];
    E.push({id:Si.id,k,t:tNow,r,w})}else keep.push(Si)}
  S.length=0;keep.forEach(x=>S.push(x))}
 function decode(e,al){const q=geo(al),dx=D[0]-e.r[0],dy=D[1]-e.r[1],dz=D[2]-e.r[2],len=Math.hypot(dx,dy,dz);
  const wx=e.w[0]-cfg.c0*dx/len,wy=e.w[1]-cfg.c0*dy/len;const v=(wx*q.dx+wy*q.dy)/cfg.kappa;
  const u=((e.r[0]-p*q.ex)*q.dx+(e.r[1]-p*q.ey)*q.dy)/(L/2);return {id:e.id,u,v}}
 function forward(){const S=initS(),E=[],S0=S.map(x=>({id:x.id,u:U(x),v:V(x)}));
  for(let k=0;k<cfg.steps;k++){flight(S,alpha(k),E,k*cfg.tau,+1);escapeCheck(S,alpha(k+1),k+1,(k+1)*cfg.tau,E)}
  return {S,E,S0}}
 function fidelity(S,S0,tol){let ok=0,maxd=0;const m=new Map(S.map(x=>[x.id,{u:U(x),v:V(x)}]));
  for(const s0 of S0){const x=m.get(s0.id);if(!x)continue;const d=Math.max(Math.abs(x.u-s0.u),Math.abs(x.v+s0.v));if(d<tol)ok++;maxd=Math.max(maxd,Math.min(d,9))}
  return {ok,present:S.length,frac:ok/S0.length}}
 function reverseSOnly(F){ // flip S velocities, leave E alone, run the pod on with the twist unwound
  const S=F.S.map(x=>({...x,vx:-x.vx})),E=F.E.map(e=>({...e})),Tf=cfg.steps*cfg.tau;let s=Tf;
  for(let m=1;m<=cfg.steps;m++){const k=cfg.steps-m;escapeCheck(S,alpha(k),-1,s,E);flight(S,alpha(k),E,s,+1);s+=cfg.tau}
  return {S,E}}
 function reverseFull(F){ // exact inverse map: re-admit, rotate back, retrace flight (E retraces too)
  const S=F.S.map(x=>({...x,vx:-x.vx})),Eall=F.E,Tf=cfg.steps*cfg.tau,Ein=Eall.map(e=>e);let pend=Eall.slice();
  for(let m=1;m<=cfg.steps;m++){const k=cfg.steps-m,kk=k+1,tb=kk*cfg.tau;
   const back=pend.filter(e=>e.k===kk);pend=pend.filter(e=>e.k!==kk);
   for(const e of back){const d=decode(e,alpha(kk));S.push({id:d.id,x:d.u,vx:-d.v})}
   flight(S,alpha(k),Ein,tb,-1)}
  return {S,E:pend}}
 return {cfg,forward,fidelity,reverseSOnly,reverseFull,planar,inside,alpha}}
module.exports=makeModel;

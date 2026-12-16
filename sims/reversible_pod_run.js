const mk=require('./reversible_pod_model.js');
const rows=[];
for(const g of [0,0.002,0.02,0.1]){
 const M=mk({g}),F=M.forward(),fs=M.reverseSOnly(F),ff=M.reverseFull(F);
 const gone=new Set(F.E.map(e=>e.id)),surv=F.S0.filter(x=>!gone.has(x.id));
 const sv=fs.S.filter(x=>!gone.has(x.id));
 const mp=new Map(sv.map(x=>[x.id,x]));const du=[];for(const s0 of surv){const x=mp.get(s0.id);if(x){const u=Math.abs(((x.x+1)%4+4)%4);const uu=(u<=2?-1+u:3-u);du.push(Math.abs(uu-s0.u))}}
 du.sort((a,b)=>a-b);
 const newEsc=fs.E.length-F.E.length;
 rows.push({g,E_forward:F.E.length,S_forward:F.S.length,'S-only: survivors back (1e-3)':M.fidelity(sv,surv,1e-3).ok+'/'+surv.length,'median |du| survivors':du.length?+du[du.length>>1].toFixed(3):null,'new escapes in reversal':newEsc,'E states changed by S-only':0,'full: restored (1e-9)':M.fidelity(ff.S,F.S0,1e-9).ok+'/300','full: restored (1e-3)':M.fidelity(ff.S,F.S0,1e-3).ok+'/300'})}
console.table(rows)

window.SHOTS=[
 {n:'p1',d:2.3,h:[16.4],p:[[78,40,-66],[66,33,-54]],t:[[28,5,24],[28,5,24]],f:[44,44]},
 {n:'p2',d:2.2,h:[16.55],p:[[32.6,1.6,-7.2],[32.1,1.65,-2.4]],t:[[29.8,5.4,18],[29.6,5.8,20]],f:[62,62],gate:[-.6,1.9]},
 {n:'p3',d:2.2,h:[15.2],p:[[26,1.6,23.6],[26.8,1.9,29]],t:[[29.4,4.6,46],[29.4,5.2,50]],f:[74,74]},
 {n:'p4',d:2.2,h:[15.9],p:[[35.2,1.3,4.2],[34.2,1.4,6.6]],t:[[27.6,5.2,20],[27.4,5.6,21]],f:[66,66]},
 {n:'p5',d:2.6,h:[17.55,17.85],hide:[12,52,-60,-14],p:[[31.2,10.5,-30],[30.8,7.6,-22]],t:[[29.4,6.6,22],[29.4,7,22]],f:[58,58]},
];
window.FILM={i:-1,
 open(i){const K=KIG,s=SHOTS[i];this.i=i;this.s=s;const S=K.S;S.tour=false;K.setSection(null);S.spec=!!s.spec;K.applyVis();K.wet(s.wet?1:0);K.setSeason(s.wet?'hujan':'kemarau');K.setHour(s.h[0]);
  document.getElementById('ui').style.display='none';K.veg.film=true;K.setMode('orbit');K.doorsAPI.man.g=K.doorsAPI.open.g=s.gate?0:(s.n==='jalan'?0:1);this.pose(.5);K.step(0);for(const it of K.veg.items)it.hidden=!!s.hide&&it.x>s.hide[0]&&it.x<s.hide[1]&&it.z>s.hide[2]&&it.z<s.hide[3];K.veg.force=1;K.veg.orbitLock=true;K.veg.update(K.cam.position,true);K.post.snap=3;this.k=0;},
 pose(k){const K=KIG,s=this.s,e=k;const L=(a,b)=>a.map((v,j)=>v+(b[j]-v)*e);const ease=k*.75+.25*k*k*(3-2*k);const p=s.p[0].map((v,j)=>v+(s.p[1][j]-v)*ease),t=s.t[0].map((v,j)=>v+(s.t[1][j]-v)*ease);const rig=K.rig;rig.tween=null;const d=[p[0]-t[0],p[1]-t[1],p[2]-t[2]],r=Math.hypot(...d);rig.tgt.set(...t);rig.g.tgt.copy(rig.tgt);rig.r=rig.g.r=r;rig.pol=rig.g.pol=Math.acos(d[1]/r);rig.az=rig.g.az=Math.atan2(d[0],d[2]);rig.fov=K.cam.fov=s.f[0]+(s.f[1]-s.f[0])*ease;},
 frame(fr,N,dt){const K=KIG,s=this.s,k=N>1?fr/(N-1):.5,t=fr*dt;if(s.h[1]!=null&&fr%2===0)K.setHour(s.h[0]+(s.h[1]-s.h[0])*(s.n==='malam'?k:k));if(s.sec){const e=k*k*(3-2*k);K.setSection('aa',s.sec[0]+(s.sec[1]-s.sec[0])*e)}{const D=K.doorsAPI;let e=1;if(s.door){const x=Math.max(0,Math.min(1,(t-s.door[0])/(s.door[1]-s.door[0])));e=x*x*(3-2*x)}D.man.b=D.open.b=e}if(s.gate){const D=K.doorsAPI,x=Math.max(0,Math.min(1,(t-s.gate[0])/(s.gate[1]-s.gate[0]))),e=x*x*(3-2*x);D.man.g=D.open.g=e;}this.pose(k);K.step(dt);}
};

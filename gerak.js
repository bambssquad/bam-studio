/* Gerak: sapuan cahaya + teks pecah RGB, blur, ganti isi, menajam (pin b1/b2). Kacanya digambar kaca.js. */
{const tenang=()=>matchMedia('(prefers-reduced-motion:reduce)').matches;
const RGB=d=>`${-d}px 0 rgba(255,64,64,.75),${d}px 0 rgba(70,130,255,.85)`,NOL='0 0 0 rgba(255,64,64,0),0 0 0 rgba(70,130,255,0)';
const daun=el=>[...el.querySelectorAll('*')].filter(e=>!e.closest('svg')&&[...e.childNodes].some(n=>n.nodeType==3&&n.data.trim())||e.matches('.ik,.st')).slice(0,14);
const urut=(el,arah)=>{const r=el.getBoundingClientRect();return daun(el).map(e=>{const q=e.getBoundingClientRect();let p=arah=='naik'?(r.bottom-(q.top+q.height/2))/(r.height||1):(q.left+q.width/2-r.left)/(r.width||1);return[e,Math.min(1,Math.max(0,p))]})};
/* 0-.52 dtk teks lama pecah lalu blur, .52 isi berganti, .52-1.2 menajam menurut letaknya */
window.sapuTeks=(el,{jenis='pelangi',arah='naik',ganti}={})=>{
 if(tenang()||!el||!el.offsetWidth||getComputedStyle(el).opacity=='0'){if(el&&el._g){el._g=null}ganti&&ganti();return}
 const K=window.NL&&NL.K;if(el._g!==undefined&&el._g!==null){el._g=ganti||(()=>{});return}
 if(el._sp){ganti&&ganti();return}
 el._sp=1;el._g=ganti||(()=>{});try{K&&K.sapu(el,{jenis,arah})}catch(e){console.error(e)}
 for(const[e,p]of urut(el,arah))e.animate([{textShadow:NOL,filter:'blur(0px)',opacity:1},{textShadow:RGB(2),filter:'blur(.4px)',opacity:1,offset:.55},{textShadow:RGB(5),filter:'blur(7px)',opacity:.15}],{duration:220,delay:p*280,easing:'ease-in',fill:'forwards'});
 setTimeout(()=>{const g=el._g;el._g=null;for(const e of daun(el))e.getAnimations().forEach(a=>a.cancel());g&&g();
  for(const[e,p]of urut(el,arah))e.animate([{textShadow:RGB(5),filter:'blur(7px)',opacity:.12},{textShadow:RGB(1.6),filter:'blur(1.2px)',opacity:.95,offset:.6},{textShadow:NOL,filter:'blur(0px)',opacity:1}],{duration:340,delay:p*330,easing:'cubic-bezier(.22,1,.36,1)',fill:'backwards'});
  setTimeout(()=>el._sp=0,680)},520)};
/* angka berganti: isi baru langsung ada, datang dari blur. Saat slider digeser cepat, hanya isinya yang ganti. */
window.kilat=el=>{if(tenang()||!el||!el.animate)return;const t=performance.now();if(t-(el._k||0)<300){el._k=t;return}el._k=t;el.animate([{filter:'blur(6px)',opacity:.3,textShadow:RGB(3)},{filter:'blur(1px)',opacity:.9,textShadow:RGB(1),offset:.55},{filter:'blur(0px)',opacity:1,textShadow:NOL}],{duration:240,easing:'ease-out'})};
window.angka=(el,teks)=>{if(!el||el.textContent===String(teks))return;el.textContent=teks;kilat(el)};}

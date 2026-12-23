/* The three steps on a skill page: a round trip for the small ferry. Scrolling sails it to each stop; after the third it goes round again */
(window.__scenes=window.__scenes||[]).push(function(JV){
  const {clamp,$,$$,reduce,calm}=JV,root=$('.lp-map');if(!root)return;
  const a=$('.lp-a',root),b=$('.lp-b',root),boat=$('.lp-boat',root),li=$$('li',root),dk=$$('.lp-dock',root);let L=1,at=[],p=0,on=false,raf=0,last=0;
  function lay(){const R=root.getBoundingClientRect(),c=dk.map(d=>{const r=d.getBoundingClientRect();return[r.left-R.left+r.width/2,r.top-R.top+r.height/2]}),wide=c[1][0]-c[0][0]>80,w=R.width,h=R.height;let d;
    if(wide){const [x0,y]=c[0],x1=c[1][0],x2=c[2][0],e=Math.min(w-26,x2+Math.max(120,(x2-x1)*.62)),t=22;d=`M${x0} ${y}C${x0+(x1-x0)*.35} ${y-26} ${x0+(x1-x0)*.65} ${y+26} ${x1} ${y}S${x1+(x2-x1)*.65} ${y+26} ${x2} ${y}S${e} ${y-4} ${e} ${y-34}S${e-60} ${t} ${e-110} ${t}L${x0+40} ${t}Q${x0-22} ${t} ${x0-22} ${(t+y)/2}T${x0} ${y}Z`}
    else{const x=c[0][0],y0=c[0][1],y1=c[1][1],y2=c[2][1],q=w-14;d=`M${x} ${y0}C${x-9} ${y0+(y1-y0)*.35} ${x+9} ${y0+(y1-y0)*.65} ${x} ${y1}S${x+9} ${y1+(y2-y1)*.65} ${x} ${y2}V${h-34}Q${x} ${h-10} ${x+26} ${h-10}H${q-26}Q${q} ${h-10} ${q} ${h-36}V34Q${q} 10 ${q-26} 10H${x+26}Q${x} 10 ${x} 34Z`}
    a.setAttribute('d',d);b.setAttribute('d',d);L=a.getTotalLength();at=c.map(([x,y],i)=>{let m=1e9,s=0;for(let k=0;k<=(i?200:0);k++){const l=L*.8*k/200,q=a.getPointAtLength(l),e=Math.hypot(q.x-x,q.y-y);if(e<m){m=e;s=l}}return s/L})}
  function draw(){const q=((p%1)+1)%1,l=q*L,u=a.getPointAtLength(l),v=a.getPointAtLength(Math.min(L,l+3)),back=v.x<u.x-.4,up=Math.abs(v.x-u.x)<1.2;
    boat.style.transform=`translate3d(${u.x.toFixed(1)}px,${u.y.toFixed(1)}px,0) scaleX(${back?-1:1}) rotate(${up?0:clamp((v.y-u.y)*(back?-3:3),-12,12).toFixed(1)}deg)`;
    b.style.strokeDasharray=`${p>=1?L:l} ${L}`;li.forEach((e,i)=>e.classList.toggle('on',p>=1||q>=at[i]-.012));li.forEach((e,i)=>e.classList.toggle('here',Math.abs(q-at[i])<.03))}
  const goal=()=>{const r=root.getBoundingClientRect(),H=innerHeight;return clamp((H*.82-r.top)/Math.max(H*.5,r.height*.8),0,1)};
  function loop(now){raf=on?requestAnimationFrame(loop):0;const dt=clamp((now-last)/1000,.001,.05);last=now;const g=goal();
    if(p<at[2]||g<.999){const t=g*at[2];p+=clamp(t-(p>=1?p%1:p),-.35*dt,.3*dt)}else if(!calm)p+=.055*dt;draw()}
  if(reduce){lay();p=.999;draw();return}
  lay();draw();new IntersectionObserver(([e])=>{on=e.isIntersecting;if(on&&!raf){lay();last=performance.now();raf=requestAnimationFrame(loop)}}).observe(root);addEventListener('resize',lay);document.fonts&&document.fonts.ready.then(lay)});

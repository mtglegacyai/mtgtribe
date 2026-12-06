// titles (auto-fit to 1000 px)
const tz=$('#tz');
TL.titles.forEach((s,i)=>{const d=document.createElement('div');d.className='st';d.id='st'+i;d.innerHTML=s.html;tz.appendChild(d)});
function panel(id,t,a,b){const e=$(id),o=env(t,a,b,.35,.3);e.style.opacity=o;
 e.style.transform=`translateY(${(1-eo((t-a)/0.45))*120+eo((t-b+0.3)/0.3)*-60}px) scale(${0.92+0.08*eo((t-a)/0.45)})`;return o>0}
function pop(e,t,t0,dur=.4){const a=(t-t0)/dur;e.style.opacity=t<t0?0:cl(a*2.5);return t<t0?0.3:eb(a)}

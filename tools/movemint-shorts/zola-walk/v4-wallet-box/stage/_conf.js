// confetti (deterministic)
const CF=[];let sd=7;const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};
for(let i=0;i<110;i++)CF.push({a:rnd()*Math.PI*2,v:500+rnd()*900,c:['#ffd56b','#7ff5ea','#cbfb61','#ffffff','#19c4c4','#d6402f'][i%6],s:10+rnd()*14,r:rnd()*6,vr:(rnd()-.5)*14});
const cx=$('#conf').getContext('2d');
const BY=[1270,1100];
function confetti(t){cx.clearRect(0,0,1080,1920);C.bursts.forEach((b,bi)=>{const a=t-b;if(a<0||a>2.2)return;
 for(const p of CF){const x=540+Math.cos(p.a)*p.v*a*.9,y=BY[bi]+Math.sin(p.a)*p.v*a*.8+700*a*a;
  cx.save();cx.globalAlpha=cl(1.6-a*.75);cx.translate(x,y);cx.rotate(p.r+p.vr*a);cx.fillStyle=p.c;cx.fillRect(-p.s/2,-p.s/4,p.s,p.s/2);cx.restore()}})}

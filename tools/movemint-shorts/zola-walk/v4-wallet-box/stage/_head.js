const $=s=>document.querySelector(s);
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const eo=x=>{x=cl(x);return 1-Math.pow(1-x,3)};
const eb=x=>{x=cl(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)};
const sm=x=>{x=cl(x);return x*x*(3-2*x)};
const env=(t,a,b,fi=.3,fo=.25)=>cl(Math.min((t-a)/fi,(b-t)/fo));
const TL=window.TL,C=TL.cue;
const mk=(par,cls,html,st)=>{const d=document.createElement('div');d.className=cls;d.innerHTML=html||'';Object.assign(d.style,st||{});par.appendChild(d);return d};

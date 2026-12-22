// the delivery box: a gold parcel with a teal ribbon; its lid flips open (label: MINT, or ? in the last scene)
function boxSVG(label){return `<svg viewBox="0 0 280 250"><defs><linearGradient id="bg${label=='?'?'q':'m'}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f3c35c"/><stop offset="1" stop-color="#b5781e"/></linearGradient></defs>
 <ellipse class="glow" cx="140" cy="86" rx="120" ry="40" fill="rgba(255,236,150,.85)" opacity="0"/>
 <rect x="14" y="84" width="252" height="158" rx="16" fill="url(#bg${label=='?'?'q':'m'})" stroke="#8a5a12" stroke-width="4"/>
 <rect x="125" y="84" width="30" height="158" fill="#19c4c4"/>
 <rect x="62" y="140" width="156" height="62" rx="14" fill="#062022" stroke="#7ff5ea" stroke-width="3"/>
 <text x="140" y="187" text-anchor="middle" font-family="Anton" font-size="${label=='?'?54:44}" fill="${label=='?'?'#ffe07a':'#7ff5ea'}">${label}</text>
 <g class="lid"><rect x="2" y="46" width="276" height="44" rx="12" fill="#ffd779" stroke="#8a5a12" stroke-width="4"/><rect x="125" y="46" width="30" height="44" fill="#2fe0d6"/>
 <ellipse cx="116" cy="36" rx="30" ry="16" fill="#2fe0d6" stroke="#0b7f86" stroke-width="3" transform="rotate(-20 116 36)"/><ellipse cx="164" cy="36" rx="30" ry="16" fill="#2fe0d6" stroke="#0b7f86" stroke-width="3" transform="rotate(20 164 36)"/><circle cx="140" cy="42" r="12" fill="#bafcf6"/></g></svg>`}
const BOX=[0,1,2].map(k=>{const e=mk($('#boxes'),'bx',boxSVG('MINT'));e.style.left='70px';e.style.top='230px';return e});
$('#boxQ').innerHTML=`<div class="bx" style="left:0;top:0">${boxSVG('?')}</div>`;
const TK=[[['AAPL','STOCK','st'],['NVDA','STOCK','st'],['TSLA','STOCK','st'],['KO','STOCK','st'],['MCD','STOCK','st']],
 [['GOLD','METAL','go'],['SILVER','METAL','si'],['COPPER','FUND','cu']],
 [['USDC','DOLLAR','us'],['T-BILL','TREASURY','tb']]];
const TOK=[],MINI=[];
TK.forEach((r,k)=>r.forEach((d,i)=>{TOK.push({k,t0:C.items[k][i],e:mk($('#toks'),'tok k-'+d[2],`${d[0]}<small>${d[1]}</small>`)});
 MINI.push({k,t0:C.items[k][i]+0.62,e:mk($('#row'),'mini k-'+d[2],d[0])})}));
const nxt=k=>k<2?C.drop[k+1]-0.35:C.sR1;   // each box leaves just before the next one drops
// the chart: the token follows the real share price
const PTS=[];for(let i=0;i<=60;i++){const x=i/60*860;PTS.push([x,118-38*Math.sin(x*.011)-22*Math.sin(x*.029+1.1)-18*(x/860)])}
const pth=(n,dy)=>PTS.slice(0,Math.max(2,n)).map((p,i)=>(i?'L':'M')+p[0].toFixed(1)+' '+(p[1]+dy).toFixed(1)).join(' ');
const BARS=[];for(let i=0;i<7;i++){const b=document.createElement('i');$('#bars').appendChild(b);BARS.push(b)}
const CYC=['📈','🥇','🥈','💵','🏛️'];

const c=document.getElementById('c'),x=c.getContext('2d'),W=1080,H=1920,K='#17130A',Y='#FFD21F',R='#F0442E';
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)),pr=(t,a,b)=>cl((t-a)/(b-a)),out=p=>1-(1-p)**3,back=p=>1+2.7*(p-1)**3+1.7*(p-1)**2;
const rnd=i=>{let s=Math.sin(i*127.1+3.3)*43758.5;return s-Math.floor(s)};
function st(w=14,col=K){x.lineWidth=w;x.strokeStyle=col;x.lineCap=x.lineJoin='round'}
function circ(X,Y,r,f,w=14){x.beginPath();x.arc(X,Y,r,0,7);if(f){x.fillStyle=f;x.fill()}if(w){st(w);x.stroke()}}
function rect(a,b,w,h,f,r=10,lw=12){x.beginPath();x.roundRect(a,b,w,h,r);x.fillStyle=f;x.fill();if(lw){st(lw);x.stroke()}}
function line(p,w=14,col=K){st(w,col);x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.stroke()}
function text(s,X,Yy,sz,col='#fff',p=1){if(p<=0)return;x.save();x.translate(X,Yy);const k=.6+.4*back(p);x.scale(k,k);x.font=`900 ${sz}px Inter`;x.textAlign='center';x.textBaseline='middle';st(sz*.24);x.strokeText(s,0,0);x.fillStyle=col;x.fillText(s,0,0);x.restore()}
function bg(a,b){const g=x.createLinearGradient(0,0,0,H);g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g;x.fillRect(-60,-60,W+120,H+120)}
function stars(){for(let i=0;i<90;i++){x.globalAlpha=.3+.7*rnd(i+50);x.fillStyle='#fff';x.beginPath();x.arc(rnd(i)*W,rnd(i+200)*H,2+rnd(i+9)*4,0,7);x.fill()}x.globalAlpha=1}
const lands=[[0,-150,150,85],[90,-60,100,95],[170,120,75,150],[520,-170,210,95],[560,60,115,160],[790,-130,170,110],[900,170,95,60],[330,230,60,40]];
function earth(X,Yy,r,off,mood,blink){x.save();x.translate(X,Yy);x.scale(r/340,r/340);x.save();x.beginPath();x.arc(0,0,340,0,7);x.clip();x.fillStyle='#2B8CF0';x.fillRect(-340,-340,680,680);
 x.fillStyle='#46C25B';for(const l of lands)for(const k of[-1200,0,1200]){let q=((l[0]+off)%1200+1200)%1200-600+k;x.beginPath();x.ellipse(q,l[1],l[2],l[3],.2,0,7);x.fill()}
 x.fillStyle='#fff';x.beginPath();x.ellipse(0,-345,190,60,0,0,7);x.ellipse(0,345,210,55,0,0,7);x.fill();
 {const g=x.createRadialGradient(-90,-90,230,-60,-60,430);g.addColorStop(0,'rgba(10,20,70,0)');g.addColorStop(1,'rgba(10,20,70,.42)');x.fillStyle=g;x.fillRect(-340,-340,680,680)}x.restore();circ(0,0,340,null,18);
 const s=mood=='shock';for(const e of[-105,105]){if(blink){line([[e-45,-30],[e+45,-30]],16)}else{circ(e,-30,s?88:64,'#fff',14);circ(e+(s?0:12),-30,s?20:32,K,0)}}
 if(s){x.beginPath();x.ellipse(0,140,55,78,0,0,7);x.fillStyle=K;x.fill();x.beginPath();x.ellipse(0,180,34,26,0,0,7);x.fillStyle=R;x.fill()}
 else{st(16);x.beginPath();x.arc(0,80,75,.35,2.8);x.stroke()}x.restore()}
function man(X,Yy,s,rot,fl,t){x.save();x.translate(X,Yy);x.rotate(rot);x.scale(s,s);const w=fl?Math.sin(t*28)*22:0;
 line([[0,70],[-40-w,160],[-55-w,235]],24);line([[0,70],[40+w,160],[55+w,235]],24);
 line([[0,-50],[-80,fl?-120+w:25]],22);line([[0,-50],[80,fl?-110-w:25]],22);
 rect(-44,-85,88,165,R,34,14);circ(0,-160,82,'#fff',14);
 for(const e of[-30,32]){circ(e,-170,fl?26:15,fl?'#fff':K,fl?9:0);if(fl)circ(e,-170,8,K,0)}
 if(fl){x.beginPath();x.ellipse(0,-118,19,25,0,0,7);x.fillStyle=K;x.fill()}else line([[-22,-128],[22,-128]],9);x.restore()}
function car(X,Yy,s,rot,col){x.save();x.translate(X,Yy);x.rotate(rot);x.scale(s,s);rect(-70,-75,140,75,'#BFE8FF',28);rect(-130,-20,260,75,col,24);circ(-75,58,34,'#444');circ(75,58,34,'#444');x.restore()}
function cow(X,Yy,s,rot){x.save();x.translate(X,Yy);x.rotate(rot);x.scale(s,s);for(const l of[-75,-35,40,80])line([[l,40],[l,115]],20);rect(-110,-55,220,115,'#fff',45);x.fillStyle=K;x.beginPath();x.ellipse(-45,-10,34,26,.4,0,7);x.ellipse(45,18,26,18,0,0,7);x.fill();rect(90,-105,90,90,'#fff',30);rect(110,-52,84,44,'#FFB3BF',20,10);circ(125,-78,9,K,0);x.restore()}
function house(X,b,w,h,col,roof=1,sk=0){x.save();x.translate(X,b);x.transform(1,0,sk,1,0,0);rect(0,-h,w,h+20,col,6);for(let i=0;i<Math.floor(h/120);i++)for(let j=0;j<2;j++)rect(w*(.18+j*.4),-h+35+i*120,w*.24,58,'#FFF3B0',6,8);if(roof){x.beginPath();x.moveTo(-25,-h);x.lineTo(w/2,-h-95);x.lineTo(w+25,-h);x.closePath();x.fillStyle=R;x.fill();st(12);x.stroke()}x.restore()}
function streaks(t,n,col,v,y0,y1){for(let i=0;i<n;i++){const L=160+rnd(i)*380,q=((rnd(i+70)*1800+t*v*(.7+rnd(i+30)*.6))%1900)-500;x.globalAlpha=.75;line([[q,y0+rnd(i+11)*(y1-y0)],[q+L,y0+rnd(i+11)*(y1-y0)]],5+rnd(i+5)*9,col)}x.globalAlpha=1}
function shake(t,a){x.translate(Math.sin(t*91)*a,Math.cos(t*77)*a)}

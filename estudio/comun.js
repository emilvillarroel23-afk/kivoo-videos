// Compartido: escenas S, cortes A, luna, subtítulos
const NS=Math.max(...LIN.map(l=>l.s))+1,S=[...Array(NS).keys()].map(i=>LIN.filter(l=>l.s==i)),A=S.map((l,i)=>i?l[0].a-.08:0);A.push(DUR);
const NIGHT=['#1A1450','#3B1D6E'];
function moon(X,Yy,r,face=1,t=0){circ(X,Yy,r,'#F4EFDC',16);x.fillStyle='#D9D0B4';for(const[a,b,q]of[[-.5,-.45,.17],[.5,-.55,.12],[.58,.3,.2],[-.35,.6,.14],[.05,-.72,.09]]){x.beginPath();x.arc(X+a*r,Yy+b*r,q*r,0,7);x.fill()}
 if(face){for(const k of[-1,1]){if(t%2.7>2.58)line([[X+k*r*.27-r*.1,Yy-r*.05],[X+k*r*.27+r*.1,Yy-r*.05]],10);else circ(X+k*r*.27,Yy-r*.05,r*.075,K,0)}st(12);x.beginPath();x.arc(X,Yy+r*.12,r*.2,.3,2.84);x.stroke()}}
function wrap(s,max,sz){x.font=`900 ${sz}px Inter`;const o=[];let l='';for(const w of s.split(' ')){if(l&&x.measureText(l+' '+w).width>max){o.push(l);l=w}else l=l?l+' '+w:w}o.push(l);return o}
const HOT=window.HOTX||/luna|desapareciera|kivoo|oscuridad|mil|mar|mitad|peor|tambalearse|adiós|cuatro|centímetros|comentarios/i;
function caps(T){const l=LIN.findLast(q=>T>=q.a-.04)||LIN[0];const w=l.t.split(' '),c=[];let b=[];for(const q of w){b.push(q);if(b.join(' ').length>=15||/[,.:?!]$/.test(q)&&b.length>1){c.push(b);b=[]}}if(b.length){if(c.length&&b.join(' ').length<6)c[c.length-1].push(...b);else c.push(b)}
 const tot=l.t.length;let p=0,i=0,st0=0;const f=(T-l.a)/(l.b-l.a);for(let j=0;j<c.length;j++){if(f>=p/tot){i=j;st0=p/tot}p+=c[j].join(' ').length+1}
 const s=c[i].join(' ').toUpperCase(),sz=104,L=wrap(s,900,sz),el=(T-l.a)-st0*(l.b-l.a),pp=T<.5?1:cl(el/.12+.3);L.forEach((q,j)=>text(q,540,430+(j-(L.length-1)/2)*122,sz,HOT.test(q)?Y:'#fff',pp))}

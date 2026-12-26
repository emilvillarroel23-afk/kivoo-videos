// Kivoo: bombilla presentadora. m=boca 0..1, o={look,armL,armR,mood,glow}
function kivoo(X,Y0,s,t,m,o={}){const {look=0,armL=.5,armR=.5,mood='ok',glow=0,grin=0,gafas=0,col=Y,hook=1}=o;x.save();x.translate(X,Y0+Math.sin(t*5)*6);x.scale(s,s);x.rotate(Math.sin(t*2.6)*.035);
 if(glow){const g=x.createRadialGradient(0,-60,120,0,-60,900);g.addColorStop(0,`rgba(255,225,90,${.75*glow})`);g.addColorStop(1,'rgba(255,210,31,0)');x.fillStyle=g;x.beginPath();x.arc(0,-60,900,0,7);x.fill()}
 for(const k of[-1,1]){line([[k*45,265],[k*50,355]],22);line([[k*50,355],[k*88,357]],26)}
 const arm=(k,a)=>{const ex=k*(265+15*a),ey=130-a*300+Math.sin(t*8+k)*10;x.beginPath();st(22);x.moveTo(k*165,60);x.quadraticCurveTo(k*255,110-a*60,ex,ey);x.stroke();circ(ex,ey,27,'#fff',12)};arm(-1,armL);arm(1,armR);
 rect(-78,170,156,100,'#B9C0CC',24,14);line([[-72,203],[72,196]],10);line([[-72,237],[72,230]],10);
 x.beginPath();x.moveTo(-92,180);x.bezierCurveTo(-92,115,-205,60,-205,-75);x.arc(0,-75,205,Math.PI,0);x.bezierCurveTo(205,60,92,115,92,180);x.closePath();x.fillStyle=col;x.fill();st(18);x.stroke();
 line([[-150,-120],[-128,-172],[-92,-208]],17,'#FFF6C9');
 if(hook){x.save();x.translate(8,-300);x.rotate(Math.sin(t*7)*.1);st(38);const q=()=>{x.beginPath();x.moveTo(-42,-62);x.bezierCurveTo(-40,-130,58,-128,50,-62);x.bezierCurveTo(46,-28,0,-30,0,18);x.stroke()};q();st(19,R);q();x.restore()}
 const bl=t%3.1>2.98,sh=mood=='shock';for(const k of[-1,1]){const ex=k*74;if(bl)line([[ex-36,-85],[ex+36,-85]],14);else{circ(ex,-85,sh?62:52,'#fff',12);circ(ex+look*20,-82,sh?17:27,K,0);circ(ex+look*20+8,-92,sh?5:9,'#fff',0)}
  const by=sh?-178:-162;if(mood=='sad')line([[ex-34,by+(k<0?12:-10)],[ex+34,by+(k<0?-10:12)]],13);else{st(13);x.beginPath();x.arc(ex,by+38,46,3.85,5.57);x.stroke()}}
 for(const k of[-1,1]){x.fillStyle='rgba(240,68,46,.35)';x.beginPath();x.ellipse(k*138,-14,28,17,0,0,7);x.fill()}
 if(grin){x.save();x.beginPath();x.moveTo(-78,0);x.quadraticCurveTo(0,22,78,0);x.bezierCurveTo(74,104,-74,104,-78,0);x.closePath();x.fillStyle='#5B1410';x.fill();x.save();x.clip();x.fillStyle=R;x.beginPath();x.ellipse(0,84,48,30,0,0,7);x.fill();x.restore();x.beginPath();x.moveTo(-78,0);x.quadraticCurveTo(0,22,78,0);x.bezierCurveTo(74,104,-74,104,-78,0);x.closePath();st(13);x.stroke();x.restore()}
 else if(m>.08){const h=12+58*m,w=48+14*(1-m);x.save();x.beginPath();x.ellipse(0,28,w,h,0,0,7);x.fillStyle='#5B1410';x.fill();x.clip();x.fillStyle=R;x.beginPath();x.ellipse(0,28+h*.8,w*.7,h*.55,0,0,7);x.fill();x.restore();st(12);x.beginPath();x.ellipse(0,28,w,h,0,0,7);x.stroke()}
 else{st(14);x.beginPath();if(mood=='sad')x.arc(0,65,42,3.6,5.8);else if(sh)x.ellipse(0,32,20,16,0,0,7);else x.arc(0,0,50,.4,2.74);x.stroke()}
 if(gafas){for(const k of[-1,1]){rect(k*76-66,-128,132,84,K,24,8);line([[k*76-38,-108],[k*76-12,-108]],10,'#fff')}line([[-12,-98],[12,-98]],14)}x.restore()}

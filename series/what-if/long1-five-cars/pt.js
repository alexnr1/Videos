const PI=Math.PI,sin=Math.sin,cos=Math.cos,abs=Math.abs,min=Math.min,max=Math.max,floor=Math.floor,clamp=(x,a=0,b=1)=>min(b,max(a,x)),lerp=(a,b,k)=>a+(b-a)*k;
eval(require('fs').readFileSync(__dirname+'/phys.js','utf8').replace(/const (BD|bump|run) /g,'var $1 '));
const R=[bump(.1,.55),bump(.5,1.7),bump(1.5,3.6),bump(4,11),bump(12,32),bump(60,130)];
const J=(n,k,r,o)=>{const t0=Date.now(),d=run(k,R[r],o),P=d.d,mx=Math.max(...P.map(e=>e[1]-R[r](e[0]))),e=P[P.length-1];const pass=d.when(e=>e[0]>R[r].hl+2);console.log(n.padEnd(12),'end z',e[0].toFixed(1),'y',e[1].toFixed(2),'th',e[2].toFixed(2),'v',e[5].toFixed(1),'| over at',pass.toFixed(2),'| max gap',mx.toFixed(2),'| th',Math.min(...P.map(e=>e[2])).toFixed(2),Math.max(...P.map(e=>e[2])).toFixed(2),'| hits',d.hits.slice(0,7).map(h=>h[0].toFixed(2)+h[1][0]+h[2].toFixed(1)).join(' '),Date.now()-t0+'ms')};
J('nan1','nan',0,{z0:-12,v:()=>4,T:7});J('tony1','tony',0,{z0:-12,v:()=>6,T:6});J('bus1','bus',0,{z0:-14,v:()=>6,T:6});J('dave1','dave',0,{z0:-10,v:()=>5,T:5});J('chad1','chad',0,{z0:-30,v:()=>22,T:5});
J('nan2','nan',1,{z0:-12,v:()=>4,T:7});J('tony2','tony',1,{z0:-20,v:()=>14,T:5});J('bus2','bus',1,{z0:-30,v:()=>17,T:5});J('dave2','dave',1,{z0:-16,v:()=>13,T:5});
J('nan3','nan',2,{z0:-12,v:()=>2.6,T:12});J('tony3','tony',2,{z0:-20,v:()=>9,T:7});J('bus3','bus',2,{z0:-16,v:()=>4,T:9});
J('mon4','mon',3,{z0:-40,v:()=>20,T:7});J('dave4','dave',3,{z0:-40,v:()=>24,T:6,pow:2});J('nan4','nan',3,{z0:-20,v:()=>4,T:14});J('tony4','tony',3,{z0:-40,v:()=>7.2,T:12,pow:.9});
J('mon5','mon',4,{z0:-60,v:()=>24,T:10});J('nan5','nan',4,{z0:-38,v:()=>6,T:20});J('mon6','mon',5,{z0:-150,v:()=>34,T:16,pow:.9});

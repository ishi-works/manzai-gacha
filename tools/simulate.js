// Runs the live game's own engine (extracted from index.html) many times. Usage: node tools/simulate.js [runs]
const fs=require('fs'),path=require('path');
const h=fs.readFileSync(path.join(__dirname,'../index.html'),'utf8');
const code=h.slice(h.indexOf('const ST='),h.indexOf('/* ---------- ui'));
const A=new Function('gtag','document',code+';return {roll,yearStepAlloc,choose,R,pick,randAlloc}')(()=>{},{getElementById:()=>({})});
const N=+process.argv[2]||1e6, M=Math.round(N*.3);
const pct=(a,b,d=2)=>(a/b*100).toFixed(d);
function run(n,alloc,style){
  const o={n,best:Array(8).fill(0),split:0,splitY:Array(16).fill(0),winY:Array(16).fill(0),y15:0,star:{},gate:{}};
  for(let i=0;i<n;i++){const s=A.roll(),t=s.stars.neta+s.stars.kake+s.stars.hana,g=s.gate;
    while(!s.over){s.style=style();A.yearStepAlloc(s,alloc(s));if(s.pend!=null&&!s.over)A.choose(s,Math.floor(A.R()*2))}
    o.best[Math.max(0,s.best)]++;const w=s.best===7,f=s.best>=5,sp=s.over.includes('解散');
    if(w)o.winY[s.year]++;if(sp){o.split++;o.splitY[s.year]++}if(s.year>=15)o.y15++;
    for(const [k,b] of [['star',t<=6?'3-6':t<=9?'7-9':t<=12?'10-12':'13-15'],['gate',g]]){const x=o[k][b]=o[k][b]||{n:0,w:0,f:0};x.n++;w&&x.w++;f&&x.f++}}
  return o}
const sum=o=>`win ${o.best[7]} (${pct(o.best[7],o.n)}%) final ${pct(o.best[5]+o.best[6]+o.best[7],o.n)}% split ${pct(o.split,o.n,1)}% y15 ${pct(o.y15,o.n,1)}%`;
const mix=k=>s=>s.money<-20?{neta:k==='neta'?7:0,stage:k==='stage'?7:0,sns:k==='sns'?7:0,work:k==='work'?12:5}:{neta:0,stage:0,sns:0,work:0,[k]:12};
const o=run(N,A.randAlloc,()=>'usual');
console.log('MAIN',sum(o));console.log(JSON.stringify(o));
for(const st of ['safe','bet'])console.log('style',st,sum(run(M,A.randAlloc,()=>st)));
console.log('style omakase',sum(run(M,A.randAlloc,()=>A.pick(['safe','usual','bet']))));
for(const k of ['neta','stage','sns','work'])console.log('all',k,sum(run(M,mix(k),()=>'usual')));
console.log('even neta4 stage5 work3',sum(run(M,()=>({neta:4,stage:5,work:3,sns:0}),()=>'usual')));

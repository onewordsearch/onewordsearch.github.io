"use strict";
const $=id=>document.getElementById(id),mode=document.querySelector("[data-mode]").dataset.mode;
const load=(k,d)=>{try{return JSON.parse(localStorage.getItem(k))??d}catch(e){return d}},save=(k,v)=>{try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}};
const n0=new Date(),today=Math.round((Date.UTC(n0.getFullYear(),n0.getMonth(),n0.getDate())-Date.UTC(2027,0,1))/864e5);
const date=d=>new Date(Date.UTC(2027,0,1+d)).toLocaleDateString("en-GB",{timeZone:"UTC",day:"numeric",month:"long",year:"numeric"});
const seeded=s=>()=>{s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t^=t+Math.imul(t^t>>>7,61|t);return((t^t>>>14)>>>0)/4294967296};
const DIRS=[[0,1,"right"],[1,0,"down"],[1,1,"diagonally down-right"],[1,-1,"diagonally down-left"],[0,-1,"left (backwards)"],[-1,0,"up"],[-1,-1,"diagonally up-left"],[-1,1,"diagonally up-right"]];
let day=today,P,start,timer,tries,first,done,revealed,step;
// every straight line of length len
function lines(size,len){const out=[];for(let r=0;r<size;r++)for(let c=0;c<size;c++)for(const[dr,dc,name]of DIRS){const er=r+dr*(len-1),ec=c+dc*(len-1);if(er<0||er>=size||ec<0||ec>=size)continue;out.push({cells:Array.from({length:len},(_,k)=>(r+dr*k)*size+c+dc*k),name,r})}return out}
const read=(g,l)=>l.cells.map(i=>g[i]).join("");
function make(size,len,rand,num,seq){const pick=a=>a[rand()*a.length|0],abc=num?"0123456789":"EEEEEEAAAAARRRRIIIIOOOOTTTTNNNNSSSLLLCCUUDDPPMMHHGBFYWKVXZJQ";
 const word=num?Array.from({length:len},()=>pick(abc)).join(""):seq==null?pick(TARGETS[len]).toUpperCase():TARGETS[len][((seq*37)%TARGETS[len].length+TARGETS[len].length)%TARGETS[len].length].toUpperCase();
 const all=lines(size,len);
 for(;;){const l=pick(all),g=Array.from({length:size*size},()=>pick(abc));l.cells.forEach((i,k)=>g[i]=word[k]);
  // the target appears once, and no other word of the same length appears
  if(all.filter(x=>read(g,x)==word).length==1&&(num||all.every(x=>read(g,x)==word||!DICT.has(read(g,x).toLowerCase()))))return{size,len,word,g,line:l}}}
function setup(){let size=5,len=5;const lv=$("level")&&$("level").value;if(lv=="medium"){size=7;len=6}if(lv=="hard"){size=9;len=7}if(mode=="numbers")size=6;
 const dated=mode=="daily"||mode=="archive";P=make(size,len,dated?seeded(day+1000):Math.random,mode=="numbers",dated?day:null);
 start=Date.now();done=revealed=false;first=null;step=0;clearInterval(timer);timer=setInterval(tick,500);tick();
 const best=load("ows-best-"+day,0),s=streak();
 $("meta").textContent=dated?date(day)+(mode=="daily"?` · Streak ${s}`:"")+(best?` · Best ${clock(best)}`:""):"";
 $("goal").textContent=mode=="numbers"?`Find ${P.word}`:`Find the hidden ${len}-letter word`;$("msg").textContent="";$("share").hidden=true;
 const box=$("grid");box.textContent="";box.style.setProperty("--n",size);
 P.g.forEach((ch,i)=>{const b=document.createElement("button");b.textContent=ch;b.dataset.i=i;b.onclick=e=>{if(e.detail==0)tap(i)};box.append(b)})}
const clock=s=>`${s/60|0}:${String(s%60).padStart(2,"0")}`,secs=()=>Math.round((Date.now()-start)/1000),tick=()=>{if(!done)$("time").textContent=clock(secs())};
const streak=()=>{const s=load("ows-streak",{n:0,d:-99});return s.d>=today-1?s.n:0};
const paint=(cells,cls)=>{for(const b of $("grid").children){b.classList.remove(cls);if(cells.includes(+b.dataset.i))b.classList.add(cls)}};
function between(a,b){const s=P.size,r=a/s|0,c=a%s,dr=(b/s|0)-r,dc=b%s-c,k=Math.max(Math.abs(dr),Math.abs(dc));if(dr&&dc&&Math.abs(dr)!=Math.abs(dc))return[a];return Array.from({length:k+1},(_,j)=>(r+Math.sign(dr)*j)*s+c+Math.sign(dc)*j)}
function check(cells){if(done)return;const w=cells.map(i=>P.g[i]).join("");
 if(w!=P.word){$("msg").textContent=cells.length>1?"Not that one. Keep looking.":"";paint([],"sel");return}
 done=true;const t=secs();paint(cells,"found");paint([],"sel");
 if(revealed){$("msg").textContent=`${P.word} (revealed, not counted)`;return}
 $("msg").textContent=`Solved: ${P.word} in ${clock(t)}`;$("share").hidden=false;P.t=t;
 if(mode=="daily"||mode=="archive"){const b=load("ows-best-"+day,0);if(!b||t<b)save("ows-best-"+day,Math.max(t,1))}
 if(mode=="daily"){const s=load("ows-streak",{n:0,d:-99});if(s.d!=today){save("ows-streak",{n:streak()+1,d:today});$("meta").textContent=date(day)+` · Streak ${streak()}`}}}
function tap(i){if(first==null){first=i;paint([i],"sel")}else{const f=first;first=null;check(between(f,i))}}
let down=null;const under=e=>{const b=document.elementFromPoint(e.clientX,e.clientY)?.closest("#grid button");return b?+b.dataset.i:null};
$("grid").onpointerdown=e=>{down=under(e)};
$("grid").onpointermove=e=>{const i=under(e);if(down!=null&&i!=null&&i!=down){first=null;paint(between(down,i),"sel")}};
addEventListener("pointerup",e=>{if(down==null)return;const i=under(e),f=down;down=null;if(i==null){first=null;paint([],"sel")}else if(i==f)tap(i);else{first=null;check(between(f,i))}});
addEventListener("pointercancel",()=>{down=null;paint([],"sel")});
$("hint").onclick=()=>{const l=P.line;const h=[`First letter: ${P.word[0]}`,`Direction: ${l.name}`,`It starts in row ${l.r+1}`];$("msg").textContent=h[Math.min(step++,2)]};
$("solve").onclick=()=>{revealed=true;done=false;paint(P.line.cells,"found");done=true;$("msg").textContent=`Answer: ${P.word}`};
$("share").onclick=()=>{const t=`One Word Search${mode=="daily"||mode=="archive"?" "+date(day):""}: solved in ${clock(P.t)} ${location.href}`;if(navigator.share)navigator.share({text:t}).catch(()=>{});else navigator.clipboard?.writeText(t).then(()=>$("msg").textContent="Copied to clipboard",()=>$("msg").textContent=t)};
$("next").onclick=setup;$("next").hidden=mode=="daily"||mode=="archive";
if($("level"))$("level").onchange=setup;
if($("day")){for(let d=today;d>=0&&d>today-90;d--)$("day").add(new Option(date(d),d));$("day").onchange=()=>{day=+$("day").value;setup()}}
setup();

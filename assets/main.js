(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)],R=window.RW||{};R.whatsapp=R.whatsapp||"447562747500";
const PH='<a href="/book-a-ride/">Use our booking form</a>';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
$$("[data-tel]").forEach(e=>{if(R.phone){e.href="tel:"+R.phone;}else e.href="/contact/"});
$$("[data-phone]").forEach(e=>e.innerHTML=R.phone?`<a href="tel:${esc(R.phone)}">${esc(R.phone)}</a>`:PH);
$$("[data-email]").forEach(e=>e.innerHTML=R.email?`<a href="mailto:${esc(R.email)}">${esc(R.email)}</a>`:PH);
$$("[data-address]").forEach(e=>{if(R.address){e.innerHTML=esc(R.address);return}const p=e.previousElementSibling;if(p&&p.tagName=="SMALL"){p.textContent="Location";e.remove()}else if(p&&p.tagName=="B"){const n=e.nextSibling;if(n&&n.nodeName=="BR")n.remove();p.remove();e.remove()}else e.remove()});
$$("[data-wa]").forEach(e=>e.innerHTML=R.whatsapp?`<p><a class="btn" href="https://wa.me/${esc(R.whatsapp)}" target="_blank" rel="noopener">WhatsApp us</a></p>`:"");
$$("[data-year]").forEach(e=>e.textContent=new Date().getFullYear());
const bg=$("#bg"),ln=$("#links");bg&&bg.addEventListener("click",()=>{const o=ln.classList.toggle("open");bg.setAttribute("aria-expanded",o)});
addEventListener("scroll",()=>$("#hd").classList.toggle("solid",scrollY>10),{passive:true});
const today=new Date().toISOString().slice(0,10);$$('input[type=date]').forEach(i=>i.min=today);
const chk=f=>{let bad=0;$$("[required]",f).forEach(i=>{const e=i.parentElement.querySelector(".err"),x=!i.value.trim()||(i.type=="email"&&!/^\S+@\S+\.\S+$/.test(i.value));if(e)e.textContent=x?"Please complete this field correctly.":"";if(x)bad++});return!bad};
const send=async(subject,body)=>{if(R.form){try{const r=await fetch(R.form,{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify({subject,_subject:subject,_captcha:"false",_template:"box",message:body})});if(r.ok)return"sent"}catch(e){}}
if(R.email){location.href="mailto:"+R.email+"?subject="+encodeURIComponent(subject)+"&body="+encodeURIComponent(body);return"mail"}return"none"};
const msg=r=>r==="sent"?"Thank you. Your request has been sent and our team will confirm your quote shortly.":r==="mail"?"Opening your email app. Your request is not sent until you press Send there.":r==="fail"?"Sorry, we could not send this. Please call us instead.":"Thank you. Online sending is not connected yet, so please call or email us to confirm your booking.";
/* booking */
const bf=$("#bf");if(bf){const q=new URLSearchParams(location.search);["j","a","b","d","t","p","l"].forEach(k=>{if(q.get(k)&&bf[k])bf[k].value=q.get(k)});if(q.get("r"))bf.r.checked=true;
let sel=["saloon","mpv","large"].includes(q.get("v"))?q.get("v"):"saloon";const N={saloon:"Standard saloon",mpv:"MPV",large:"Large MPV"};
const sync=()=>{bf.querySelector("#ret").hidden=!bf.r.checked;bf.querySelector("#air").hidden=bf.j.value!=="Airport transfer"};
const sm=()=>{sync();const pr=(R.prices||{})[sel];$$("#vs button").forEach(b=>b.classList.toggle("on",b.dataset.v==sel));
const rows=[["Journey",bf.j.value],["From",bf.a.value||"–"],["To",bf.b.value||"–"],["When",((bf.d.value||"–")+" "+bf.t.value).trim()],["Passengers",bf.p.value],["Luggage",bf.l.value],["Vehicle",N[sel]]];
if(bf.r.checked)rows.push(["Return",((bf.rd.value||"–")+" "+bf.rt.value).trim()]);if(bf.cs.checked)rows.push(["Child seat","Requested"]);rows.push(["Price",pr==null?"Confirmed by our team":"£"+pr]);
$("#sm").innerHTML=rows.map(r=>`<div class="r"><span>${r[0]}</span><b>${esc(r[1])}</b></div>`).join("")};
bf.addEventListener("input",sm);bf.addEventListener("change",sm);$$("#vs button").forEach(b=>b.addEventListener("click",()=>{sel=b.dataset.v;sm()}));sm();
bf.addEventListener("submit",async e=>{e.preventDefault();if(!chk(bf)){const f=$(".err:not(:empty)",bf);f&&f.scrollIntoView({block:"center"});return}
const L=[["Journey type",bf.j.value],["Pickup",bf.a.value],["Destination",bf.b.value],["Date",bf.d.value],["Time",bf.t.value],["Passengers",bf.p.value],["Luggage",bf.l.value],["Vehicle",N[sel]],["Return",bf.r.checked?bf.rd.value+" "+bf.rt.value:"No"],["Airport",bf.ap.value],["Terminal",bf.tm.value],["Flight",bf.f.value],["Extra stops",bf.s.value],["Child seat",bf.cs.checked?"Yes":"No"],["Accessibility",bf.ac.value],["Instructions",bf.i.value],["Name",bf.n.value],["Mobile",bf.c.value],["Email",bf.e.value]].filter(x=>x[1]).map(x=>x.join(": ")).join("\n");
const r=await send("Road Wise Taxi booking request",L);$("#bs").textContent=msg(r)})}
/* coverage */
const af=$("#af");if(af)af.addEventListener("submit",e=>{e.preventDefault();const q=af.q.value.trim().toLowerCase(),out=$("#ar");if(!q){out.textContent="Please enter a postcode or town.";return}
const known=["gloucester","quedgeley","hardwicke","kingsway","hunts grove","longlevens","elmbridge","abbeydale","abbeymead","barnwood","hucclecote","brockworth","churchdown","innsworth","matson","tuffley","upton st leonards","painswick","moreton valence","cheltenham","stroud","stonehouse","tewkesbury","newent","dursley","cirencester","cinderford","coleford","forest of dean"];
out.textContent=known.some(k=>q.includes(k))||/^gl\d/.test(q)?"This is in our suggested area. Request a quote and we will confirm your journey.":"We can quote other destinations in advance. Please contact our team with your pickup and destination."});
/* contact */
const cf=$("#cf");if(cf)cf.addEventListener("submit",async e=>{e.preventDefault();if(!chk(cf))return;const r=await send("Road Wise Taxi enquiry",`Name: ${cf.n.value}\nEmail: ${cf.e.value}\n\n${cf.m.value}`);$("#cs").textContent=msg(r)});
/* ===== MOTION ===== */
const RM=matchMedia("(prefers-reduced-motion:reduce)").matches,FINE=matchMedia("(hover:hover) and (pointer:fine)").matches;
/* reveal with stagger */
if("IntersectionObserver"in window&&!RM){const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add("in");io.unobserve(x.target)}}),{threshold:.12,rootMargin:"0px 0px -6% 0px"});
$$(".g3,.g4,.steps,.strip ul,.chips,.fcols").forEach(g=>[...g.children].forEach((c,i)=>c.style.setProperty("--d",(i%6)*.09+"s")));
$$(".card,.steps li,.note,.strip li,.chips li,.sh,.faq details,.split>div,.done").forEach(e=>{e.classList.add("rv");io.observe(e)})}
/* progress, header, back-to-top */
const pg=document.createElement("div");pg.id="pg";document.body.prepend(pg);
const up=document.createElement("button");up.className="up";up.setAttribute("aria-label","Back to top");up.innerHTML='<svg viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7"/></svg>';up.onclick=()=>scrollTo({top:0,behavior:"smooth"});document.body.append(up);
const hero=$(".hero");let tk=0;
const onS=()=>{tk=0;const h=document.documentElement,m=h.scrollHeight-innerHeight;pg.style.transform=`scaleX(${m>0?scrollY/m:0})`;up.classList.toggle("on",scrollY>600);if(hero&&!RM&&scrollY<900)hero.style.setProperty("--py",(scrollY*.12)+"px")};
addEventListener("scroll",()=>{if(!tk)tk=requestAnimationFrame(onS)},{passive:true});onS();
/* parallax hero content */
if(hero&&!RM){const t=$(".hero-in");addEventListener("scroll",()=>{if(scrollY<900)t.style.transform=`translateY(${scrollY*.06}px)`},{passive:true})}
/* card spotlight + 3D tilt */
if(FINE&&!RM)$$(".card").forEach(c=>{c.addEventListener("pointermove",e=>{const r=c.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;c.style.setProperty("--mx",x+"px");c.style.setProperty("--my",y+"px");
c.style.transform=`perspective(900px) rotateX(${((y/r.height)-.5)*-6}deg) rotateY(${((x/r.width)-.5)*6}deg) translateY(-4px)`});c.addEventListener("pointerleave",()=>{c.style.transform=""})});
/* button ripple */
$$(".btn").forEach(b=>b.addEventListener("pointerdown",e=>{const r=b.getBoundingClientRect(),s=Math.max(r.width,r.height)/2,d=document.createElement("span");d.className="rp";d.style.cssText=`width:${s}px;height:${s}px;left:${e.clientX-r.left-s/2}px;top:${e.clientY-r.top-s/2}px`;b.append(d);setTimeout(()=>d.remove(),650)}));
/* chat widget */
{const n=R.whatsapp,L=(t,j)=>n?`https://wa.me/${esc(n)}?text=${encodeURIComponent(t)}`:(j||"/contact/");
const Q=[["Get a quote","Hi Road Wise Taxi, I would like a quote for a journey.","/book-a-ride/"],["Airport transfer","Hi, I would like to book an airport transfer.","/book-a-ride/?j=Airport+transfer"],["Which vehicle do I need?","Hi, which vehicle would suit my group and luggage?","/our-fleet/"],["Wedding or event transport","Hi, I would like to ask about wedding or event transport.","/wedding-event-transport/"]];
const w=document.createElement("button");w.className="wa";w.setAttribute("aria-label","Chat with us");w.setAttribute("aria-expanded","false");w.innerHTML='<svg viewBox="0 0 24 24"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-3.9-4.7-4.1-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .5l-.4.6-.3.4c-.1.1-.3.3-.1.5.5.8 1.1 1.5 1.9 2.1.9.7 1.7.9 2 1 .2.1.4.1.5-.1l.8-.9c.2-.2.3-.2.5-.1l1.8.9c.2.1.4.2.4.3.1.1.1.6-.1 1.2z"/></svg>';
const p=document.createElement("div");p.className="wp";p.setAttribute("role","dialog");p.setAttribute("aria-label","Chat with Road Wise Taxi");
p.innerHTML=`<header><div><b>Road Wise Taxi</b><small>${n?"Chat on WhatsApp":"How can we help?"}</small></div><button aria-label="Close">×</button></header><div class="bd"><p class="bb">Hello! 👋 How can we help with your journey?</p>${Q.map(q=>`<a href="${L(q[1],q[2])}"${n?' target="_blank" rel="noopener"':""}>${q[0]}<span>→</span></a>`).join("")}</div>`;
const tg=o=>{const x=o??!p.classList.contains("on");p.classList.toggle("on",x);w.setAttribute("aria-expanded",x)};
w.onclick=()=>tg();p.querySelector("header button").onclick=()=>tg(false);addEventListener("keydown",e=>e.key=="Escape"&&tg(false));document.body.append(p,w)}

/* ===== LIQUID GLASS ===== */
{/* refraction: SVG displacement map used as backdrop-filter (Chromium); other browsers keep the blur glass */
const chromium=/Chrome\//.test(navigator.userAgent)&&!/Edg\/|OPR\//.test(navigator.userAgent)||/Edg\//.test(navigator.userAgent);
if(chromium&&!RM&&CSS.supports("backdrop-filter","url(#a)")){
document.body.insertAdjacentHTML("beforeend",'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><filter id="lg-lens" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency="0.006 0.012" numOctaves="2" seed="7" result="n"/><feGaussianBlur in="n" stdDeviation="3" result="nb"/><feDisplacementMap in="SourceGraphic" in2="nb" scale="22" xChannelSelector="R" yChannelSelector="G"/></filter></svg>');
document.documentElement.classList.add("refract")}
/* nav lens: glass capsule glides to hovered/current link */
const nl=$("#links");
if(nl&&!RM){const lens=document.createElement("span");lens.className="lens";lens.setAttribute("aria-hidden","true");nl.prepend(lens);
const cur=()=>nl.querySelector("[aria-current]");
const to=a=>{if(!a||getComputedStyle(lens).display==="none")return lens.classList.remove("on");
lens.style.width=a.offsetWidth+"px";lens.style.height=a.offsetHeight+"px";lens.style.transform=`translate(${a.offsetLeft}px,${a.offsetTop}px)`;lens.classList.add("on")};
const rest=()=>to(cur());
nl.querySelectorAll("a").forEach(a=>{a.addEventListener("pointerenter",()=>to(a));a.addEventListener("focus",()=>to(a))});
nl.addEventListener("pointerleave",rest);nl.addEventListener("focusout",rest);
addEventListener("resize",rest);document.fonts&&document.fonts.ready.then(rest);rest()}
/* light source follows the pointer across glass buttons */
if(FINE&&!RM)$$(".btn").forEach(b=>b.addEventListener("pointermove",e=>{const r=b.getBoundingClientRect();b.style.setProperty("--mx",(e.clientX-r.left)+"px")}));
}
})();

/* pause looping videos for people who prefer reduced motion */
try{if(matchMedia("(prefers-reduced-motion:reduce)").matches)document.querySelectorAll("video").forEach(function(v){v.removeAttribute("autoplay");v.pause()})}catch(e){}

/* ticket-style quote card: journey tabs + swap */
try{document.querySelectorAll(".qf").forEach(function(f){var h=f.querySelector('input[name="j"]'),t=f.querySelectorAll('[role="tab"]');
t.forEach(function(b){b.addEventListener("click",function(){t.forEach(function(x){x.setAttribute("aria-selected",x===b?"true":"false")});h.value=b.dataset.j})});
var sw=f.querySelector(".qf-sw");if(sw)sw.addEventListener("click",function(){var a=f.querySelector("#qa"),c=f.querySelector("#qb"),v=a.value;a.value=c.value;c.value=v;sw.classList.toggle("on")})})}catch(e){}

/* v13 horizontal booking bar: sliding glass tab, adaptive placeholders, animated swap */
try{document.querySelectorAll(".qb").forEach(function(f){
var h=f.querySelector('input[name="j"]'),tabs=[].slice.call(f.querySelectorAll('[role="tab"]')),ind=f.querySelector(".qb-ind"),
a=f.querySelector("#qa"),b=f.querySelector("#qb"),row=f.querySelector(".qb-row"),sw=f.querySelector(".qb-sw"),
PH={"Airport transfer":["Address or postcode","Airport or terminal"],"Local taxi journey":["Address or postcode","Where are you going?"],"Long-distance journey":["Address or postcode","Town, city or postcode"],"Wedding or event transport":["Address or postcode","Venue or event address"]};
function place(t){if(!ind||!t)return;ind.style.width=t.offsetWidth+"px";ind.style.height=t.offsetHeight+"px";ind.style.transform="translate("+t.offsetLeft+"px,"+t.offsetTop+"px)"}
function cur(){return tabs.filter(function(x){return x.getAttribute("aria-selected")==="true"})[0]||tabs[0]}
function pick(t,fromUser){tabs.forEach(function(x){var on=x===t;x.setAttribute("aria-selected",on?"true":"false");x.tabIndex=on?0:-1});
h.value=t.dataset.j;place(t);var p=PH[t.dataset.j];if(p){a.placeholder=p[0];b.placeholder=p[1]}
if(fromUser){f.classList.remove("ping");void f.offsetWidth;f.classList.add("ping")}}
tabs.forEach(function(t,i){t.addEventListener("click",function(){pick(t,true)});
t.addEventListener("keydown",function(e){var k=e.key==="ArrowRight"?1:e.key==="ArrowLeft"?-1:0;if(!k)return;e.preventDefault();var n=tabs[(i+k+tabs.length)%tabs.length];n.focus();pick(n,true)})});
pick(cur(),false);addEventListener("resize",function(){place(cur())});document.fonts&&document.fonts.ready&&document.fonts.ready.then(function(){place(cur())});
if(sw)sw.addEventListener("click",function(){var v=a.value;a.value=b.value;b.value=v;sw.classList.toggle("on");row.classList.remove("swp");void row.offsetWidth;row.classList.add("swp")})})}catch(e){}

/* v13 footer: WhatsApp row, map link for the address, back-to-top */
try{var RW=window.RW||{};RW.whatsapp=RW.whatsapp||"447562747500";
if(RW.whatsapp){document.querySelectorAll("[data-ft-wa]").forEach(function(li){li.hidden=false;var a=li.querySelector("[data-ft-wa-link]");a.href="https://wa.me/"+encodeURIComponent(RW.whatsapp);a.target="_blank";a.rel="noopener";a.textContent="Message us on WhatsApp"})}
if(RW.address){document.querySelectorAll(".ft [data-address]").forEach(function(s){var a=document.createElement("a");a.href="https://www.google.com/maps/search/?api=1&query="+encodeURIComponent(RW.address+", Gloucester");a.target="_blank";a.rel="noopener";a.textContent=RW.address;s.textContent="";s.appendChild(a)})}
document.querySelectorAll(".ft-up").forEach(function(b){b.addEventListener("click",function(){var rm=matchMedia("(prefers-reduced-motion:reduce)").matches;scrollTo({top:0,behavior:rm?"auto":"smooth"});var m=document.getElementById("main");if(m){m.setAttribute("tabindex","-1");m.focus({preventScroll:true})}})})}catch(e){}

/* ===== v15: typing headline, smart booking bar, animated pointer, footer reveal, smoother rendering ===== */
(function(){
var RM=matchMedia("(prefers-reduced-motion:reduce)").matches;
/* the SVG displacement refraction is the most expensive effect on the page; plain blur looks the same at this size */
try{document.documentElement.classList.remove("refract");var lf=document.getElementById("lg-lens");if(lf&&lf.parentNode)lf.parentNode.remove()}catch(e){}

/* pause looping animation in sections that are off screen */
try{if("IntersectionObserver"in window){var po=new IntersectionObserver(function(es){es.forEach(function(x){x.target.classList.toggle("off",!x.isIntersecting)})});
document.querySelectorAll(".hero,.mq,.show").forEach(function(el){po.observe(el)})}}catch(e){}

/* typing headline: writes a phrase, deletes it, writes the next */
try{var tw=document.querySelector(".tw");if(tw&&!RM){var W=tw.dataset.words.split("|"),wi=0,txt=W[0],hero=tw.closest(".hero"),lead=tw.closest(".tw-l");
var wait=function(ms){return new Promise(function(r){setTimeout(r,ms)})};
var visible=function(){return !document.hidden&&!(hero&&hero.classList.contains("off"))};
(async function run(){await wait(2600);for(;;){while(!visible())await wait(400);
lead.classList.add("tw-typing");
while(txt.length){txt=txt.slice(0,-1);tw.textContent=txt;await wait(38)}
wi=(wi+1)%W.length;await wait(260);var n=W[wi];
for(var i=1;i<=n.length;i++){txt=n.slice(0,i);tw.textContent=txt;await wait(70+Math.random()*50)}
lead.classList.remove("tw-typing");await wait(2600)}})()}}catch(e){}

/* smart booking bar */
try{var f=document.querySelector(".qb");if(f){
var a=f.querySelector("#qa"),b=f.querySelector("#qb"),d=f.querySelector("#qd"),t=f.querySelector("#qt"),j=f.querySelector('input[name="j"]'),dl=f.querySelector("#ql-to"),msg=f.querySelector(".qb-fine"),base=msg.textContent,go=f.querySelector(".qb-go");
var TO={"Airport transfer":["Heathrow Airport","Bristol Airport","Birmingham Airport","Gatwick Airport","London Luton Airport","London Stansted Airport","Manchester Airport","Cardiff Airport"],
"Local taxi journey":["Gloucester city centre","Gloucester Quays","Gloucester Railway Station","Quedgeley","Longlevens","Hucclecote","Churchdown","Cheltenham"],
"Long-distance journey":["London","Bristol","Birmingham","Cardiff","Oxford","Bath","Manchester"],
"Wedding or event transport":["Cheltenham","Stroud","Tewkesbury","Cirencester","Forest of Dean","Gloucester city centre"]};
var fill=function(){var L=TO[j.value]||[];dl.innerHTML=L.map(function(x){return'<option value="'+x.replace(/"/g,"&quot;")+'">'}).join("")};
/* smart defaults: today, and the next quarter hour at least an hour away */
var pad=function(n){return(n<10?"0":"")+n};var now=new Date();
if(d&&!d.value)d.value=now.getFullYear()+"-"+pad(now.getMonth()+1)+"-"+pad(now.getDate());
if(t&&!t.value){var s=new Date(now.getTime()+60*6e4);s.setMinutes(Math.ceil(s.getMinutes()/15)*15,0,0);t.value=pad(s.getHours())+":"+pad(s.getMinutes())}
/* "To" placeholder types through real examples for the chosen journey type */
var ex=0,timer=null;
var cycle=function(){clearTimeout(timer);if(RM){b.placeholder=(TO[j.value]||[""])[0];return}
var L=TO[j.value]||[],word=L[ex%L.length]||"",k=0,phase="in";
(function step(){if(document.activeElement===b||b.value){timer=setTimeout(step,600);return}
if(phase==="in"){k++;b.placeholder=word.slice(0,k);if(k>=word.length){phase="hold";timer=setTimeout(step,1700);return}timer=setTimeout(step,75)}
else if(phase==="hold"){phase="out";timer=setTimeout(step,40)}
else{k--;b.placeholder=word.slice(0,Math.max(k,0))||" ";if(k<=0){ex++;word=L[ex%L.length];phase="in";timer=setTimeout(step,300);return}timer=setTimeout(step,30)}})()};
f.querySelectorAll('[role="tab"]').forEach(function(tb){tb.addEventListener("click",function(){setTimeout(function(){fill();ex=0;cycle()},0)})});
fill();setTimeout(cycle,1800);
/* inline validation with a clear next step */
var bad=function(inp,text){var w=inp.closest(".qb-f");w.classList.remove("bad");void w.offsetWidth;w.classList.add("bad");msg.textContent=text;msg.classList.add("err");inp.focus()};
[a,b].forEach(function(inp){inp.addEventListener("input",function(){inp.closest(".qb-f").classList.remove("bad");if(msg.classList.contains("err")){msg.textContent=base;msg.classList.remove("err")}})});
f.addEventListener("submit",function(e){if(!a.value.trim()){e.preventDefault();bad(a,"Add your pickup address or postcode to get a quote.");return}
if(!b.value.trim()){e.preventDefault();bad(b,"Add where you are going to get a quote.");return}
if(go&&!RM){e.preventDefault();go.classList.add("busy");setTimeout(function(){f.submit()},380)}})}}catch(e){}

/* animated pointer: a soft ring that trails the mouse and reacts to links and buttons */
try{if(matchMedia("(hover:hover) and (pointer:fine)").matches&&!RM){
var r=document.createElement("div");r.className="cur";r.setAttribute("aria-hidden","true");document.body.appendChild(r);
var x=-100,y=-100,rx=x,ry=y,live=false;
addEventListener("pointermove",function(e){if(e.pointerType!=="mouse")return;x=e.clientX;y=e.clientY;if(!live){live=true;rx=x;ry=y;r.classList.add("on")}},{passive:true});
document.documentElement.addEventListener("mouseleave",function(){live=false;r.classList.remove("on")});
addEventListener("pointerdown",function(){r.classList.add("down")});addEventListener("pointerup",function(){r.classList.remove("down")});
document.addEventListener("pointerover",function(e){var el=e.target;if(!el.closest)return;
r.classList.toggle("txt",!!el.closest('input:not([type=checkbox]):not([type=radio]),textarea,select'));
r.classList.toggle("hov",!!el.closest('a,button,summary,label.qb-ret,[role=tab],.chips li'))});
(function loop(){var dx=x-rx,dy=y-ry;if(Math.abs(dx)>.1||Math.abs(dy)>.1){rx+=dx*.22;ry+=dy*.22;r.style.transform="translate3d("+rx+"px,"+ry+"px,0)"}requestAnimationFrame(loop)})()}}catch(e){}

/* footer: one staggered reveal the first time it scrolls into view */
try{var ft=document.querySelector("footer.ft");if(ft&&"IntersectionObserver"in window&&!RM){ft.classList.add("ft-anim");
var fo=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){ft.classList.add("in");fo.disconnect()}})},{threshold:.12});fo.observe(ft)}
else if(ft)ft.classList.add("in")}catch(e){}
})();

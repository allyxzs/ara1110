"""Trilingual page for ARA 1110 (EN default, PT, ES)."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1110 — Daily Movement Companion</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 85% -10%,#1d4ed8,transparent),radial-gradient(700px 500px at -10% 110%,#0369a1,transparent),#020617;color:#e0f2fe}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(125,211,252,.3);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#bae6fd;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#2563eb,#38bdf8);color:#eff6ff}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#93c5fd;max-width:760px;line-height:1.55}
.grid{display:grid;grid-template-columns:1fr 1.2fr;gap:18px;margin-top:22px}@media(max-width:860px){.grid{grid-template-columns:1fr}}
.card{background:rgba(15,23,42,.62);border:1px solid rgba(125,211,252,.25);border-radius:28px;padding:22px;backdrop-filter:blur(14px)}
.ringwrap{display:flex;flex-wrap:wrap;gap:18px;align-items:center;justify-content:center;text-align:center}
.ring{position:relative;width:min(300px,80vw);aspect-ratio:1}
.ring svg{width:100%;height:100%;transform:rotate(-90deg)}
.ring .track{fill:none;stroke:rgba(56,189,248,.16);stroke-width:20}
.ring .arc{fill:none;stroke:url(#grad);stroke-width:20;stroke-linecap:round;transition:stroke-dashoffset .6s}
.ring .center{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px}
.center b{font-size:56px;line-height:1}.center span{color:#93c5fd;text-transform:uppercase;letter-spacing:.1em;font-size:12px}
.center .steps{font-size:30px;font-weight:800;color:#7dd3fc}
.days{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:16px}
.days button{border:1px solid rgba(125,211,252,.35);border-radius:999px;padding:8px 13px;background:rgba(255,255,255,.05);color:#bae6fd;font-weight:700;cursor:pointer}
.days button.on{background:linear-gradient(90deg,#2563eb,#38bdf8);color:#eff6ff}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:14px}
.kpi{background:rgba(255,255,255,.05);border:1px solid rgba(125,211,252,.2);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block}.kpi span{color:#93c5fd;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
.bars{display:flex;align-items:flex-end;gap:10px;height:150px;margin-top:14px}
.bar{flex:1;display:flex;flex-direction:column;align-items:center;gap:6px;height:100%;justify-content:flex-end}
.bar i{display:block;width:100%;max-width:54px;border-radius:12px 12px 4px 4px;background:linear-gradient(180deg,#38bdf8,#2563eb)}
.bar span{font-size:12px;color:#93c5fd}.bar b{font-size:14px}
.rem{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px}
.rem div{flex:1 1 180px;border-radius:18px;padding:14px;background:rgba(37,99,235,.18);border:1px solid rgba(125,211,252,.35);line-height:1.45}
textarea{width:100%;min-height:120px;border-radius:16px;border:1px solid rgba(125,211,252,.3);background:#020617;color:#e0f2fe;padding:14px;font-family:monospace}
.btn{border:0;border-radius:999px;padding:12px 22px;font-weight:800;background:linear-gradient(90deg,#2563eb,#38bdf8);color:#eff6ff;cursor:pointer;margin-top:12px}
.note{color:#93c5fd;font-size:14px;line-height:1.6;margin-top:16px}
.warn{border:1px solid rgba(251,191,36,.55);background:rgba(251,191,36,.1);border-radius:18px;padding:14px 16px;line-height:1.6}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1110</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="grid">
<section class="card"><h2 data-i18n="ring"></h2>
<div class="ringwrap"><div class="ring">
<svg viewBox="0 0 240 240"><defs><linearGradient id="grad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2563eb"/><stop offset="1" stop-color="#38bdf8"/></linearGradient></defs>
<circle class="track" cx="120" cy="120" r="100"/><circle class="arc" id="arc" cx="120" cy="120" r="100"/></svg>
<div class="center"><span data-i18n="minutes"></span><b id="c-min">–</b><span class="steps" id="c-steps">–</span><span data-i18n="steps"></span><span id="c-date"></span></div>
</div></div>
<div class="days" id="days"></div><p class="note" data-i18n="ringhint"></p></section>
<section class="card"><h2 data-i18n="week"></h2><div class="kpis">
<div class="kpi"><span data-i18n="totalmin"></span><b id="k-min">–</b></div>
<div class="kpi"><span data-i18n="activedays"></span><b id="k-days">–</b></div>
<div class="kpi"><span data-i18n="streak"></span><b id="k-streak">–</b></div>
<div class="kpi"><span data-i18n="breaks"></span><b id="k-breaks">–</b></div></div>
<div class="bars" id="bars"></div>
<h2 data-i18n="reminders"></h2><div class="rem">
<div data-i18n="rembreaks"></div><div data-i18n="remstretch"></div><div data-i18n="remwater"></div></div>
</section></div>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryhint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="analyze"></button><p id="msg" class="note"></p></section>
<p class="warn" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Daily Movement Companion",subtitle:"Your week of everyday movement in one electric-blue ring: active minutes, steps, breaks from sitting, gentle stretching and hydration reminders — private and offline.",ring:"Activity ring",minutes:"active minutes",steps:"steps",ringhint:"Tap a day to see its ring. The ring fills toward the personal goal you set yourself in the data (goal_minutes).",week:"Your week",totalmin:"Total minutes",activedays:"Active days",streak:"Day streak",breaks:"Breaks",reminders:"Gentle general reminders",rembreaks:"Breaks: stand up and move a little now and then during long sitting stretches.",remstretch:"Stretching: a few gentle minutes can be part of the routine, within your comfort.",remwater:"Hydration: keep water nearby and drink regularly through the day.",try:"Log your week",tryhint:'Paste JSON like the example ({"goal_minutes":30,"records":[...]}) and summarize locally.',analyze:"Summarize week",limits:"Honest limits: this companion only organizes movement records you provide and offers general routine reminders. It does not replace a health professional, gives no diagnosis and no prescription. If you feel pain, dizziness, chest discomfort or any symptom, stop and seek professional help.",ok:"Week updated.",err:"Invalid JSON or records."},
pt:{title:"Companheiro de Movimento Diário",subtitle:"Sua semana de movimento cotidiano num anel azul elétrico: minutos ativos, passos, pausas de ficar sentado, alongamento leve e lembretes de hidratação — privado e offline.",ring:"Anel de atividade",minutes:"minutos ativos",steps:"passos",ringhint:"Toque num dia para ver o anel dele. O anel enche em direção à meta pessoal que você mesmo define nos dados (goal_minutes).",week:"Sua semana",totalmin:"Minutos totais",activedays:"Dias ativos",streak:"Sequência de dias",breaks:"Pausas",reminders:"Lembretes gerais e leves",rembreaks:"Pausas: levante-se e movimente-se um pouco de tempos em tempos em períodos longos sentado.",remstretch:"Alongamento: alguns minutos leves podem fazer parte da rotina, dentro do seu conforto.",remwater:"Hidratação: mantenha água por perto e beba regularmente ao longo do dia.",try:"Registre sua semana",tryhint:'Cole JSON como o exemplo ({"goal_minutes":30,"records":[...]}) e resuma localmente.',analyze:"Resumir semana",limits:"Limites honestos: este companheiro só organiza registros de movimento que você fornece e oferece lembretes gerais de rotina. Não substitui profissional de saúde, não dá diagnóstico nem prescrição. Se sentir dor, tontura, desconforto no peito ou qualquer sintoma, pare e procure ajuda profissional.",ok:"Semana atualizada.",err:"JSON ou registros inválidos."},
es:{title:"Compañero de Movimiento Diario",subtitle:"Tu semana de movimiento cotidiano en un anillo azul eléctrico: minutos activos, pasos, pausas de estar sentado, estiramiento suave y recordatorios de hidratación — privado y sin conexión.",ring:"Anillo de actividad",minutes:"minutos activos",steps:"pasos",ringhint:"Toca un día para ver su anillo. El anillo se llena hacia la meta personal que tú mismo defines en los datos (goal_minutes).",week:"Tu semana",totalmin:"Minutos totales",activedays:"Días activos",streak:"Racha de días",breaks:"Pausas",reminders:"Recordatorios generales y suaves",rembreaks:"Pausas: levántate y muévete un poco de vez en cuando durante largos periodos sentado.",remstretch:"Estiramiento: unos minutos suaves pueden formar parte de la rutina, dentro de tu comodidad.",remwater:"Hidratación: ten agua cerca y bebe regularmente durante el día.",try:"Registra tu semana",tryhint:'Pega JSON como el ejemplo ({"goal_minutes":30,"records":[...]}) y resume localmente.',analyze:"Resumir semana",limits:"Límites honestos: este compañero solo organiza registros de movimiento que tú aportas y ofrece recordatorios generales de rutina. No sustituye a un profesional de la salud, no da diagnóstico ni prescripción. Si sientes dolor, mareo, molestia en el pecho o cualquier síntoma, detente y busca ayuda profesional.",ok:"Semana actualizada.",err:"JSON o registros no válidos."}};
let lang=localStorage.getItem("ara1110-lang")||"en"; if(!I18N[lang])lang="en";
let data=null,sel=0;
const CIRC=2*Math.PI*100;
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 if(data)render();}
function render(){const d=data;
 document.getElementById("k-min").textContent=d.total_active_minutes;
 document.getElementById("k-days").textContent=d.active_days+"/"+d.days_recorded;
 document.getElementById("k-streak").textContent=d.streak_days;
 document.getElementById("k-breaks").textContent=d.total_breaks;
 const day=d.days[sel]||d.last_day;
 const arc=document.getElementById("arc");
 arc.style.strokeDasharray=CIRC;
 arc.style.strokeDashoffset=CIRC*(1-day.ring_percent/100);
 document.getElementById("c-min").textContent=day.active_minutes;
 document.getElementById("c-steps").textContent=day.steps.toLocaleString();
 document.getElementById("c-date").textContent=day.date+" · "+day.ring_percent+"%";
 document.getElementById("days").innerHTML=d.days.map((x,i)=>'<button data-i="'+i+'" class="'+(i===sel?"on":"")+'">'+x.date.slice(5)+'</button>').join("");
 const max=Math.max(...d.days.map(x=>x.active_minutes),d.goal_minutes);
 document.getElementById("bars").innerHTML=d.days.map(x=>'<div class="bar"><b>'+x.active_minutes+'</b><i style="height:'+Math.max(4,x.active_minutes/max*100)+'%"></i><span>'+x.date.slice(5)+'</span></div>').join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{sel=+e.dataset.i;render();});}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1110-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/semana",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0; data=await r.json(); sel=data.days.length-1; render(); document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{data=d;sel=d.days.length-1;apply();});
document.getElementById("input").value=JSON.stringify({goal_minutes:30,records:[{date:"2026-12-17",steps:5600,active_minutes:28,breaks:4,stretch_minutes:6,water_glasses:6}]},null,2);
apply();
</script></body></html>
"""

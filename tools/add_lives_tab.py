import sys
CSS_SECTION = r'''<style>
.lvbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:12px}
.lvbar button{border:1px solid var(--line);background:var(--bg);border-radius:999px;padding:8px 16px;min-height:44px}
.lvbar button[aria-pressed=true]{background:var(--band);color:var(--bandink);border-color:var(--band)}
.lvwrap{overflow-x:auto;border:1px solid var(--line);border-radius:12px;background:var(--bg)}
#lives{display:block;width:100%;min-width:920px;height:auto}
#lives text{font-family:Assistant,Arial,sans-serif;fill:var(--ink)}
#lives .ax{fill:var(--mute);font-size:12px}
#lives .grid{stroke:var(--line);stroke-width:1}
#lives .band{fill:var(--soft)}
#lives .bandt{fill:var(--mute);font-size:11px}
#lives .row{cursor:pointer}
#lives .row:hover .hl,#lives .row:focus .hl{fill:var(--soft)}
#lives .row:focus{outline:none}
#lives .nm{font-size:14px;font-weight:700}
#lives .yr{font-size:11.5px;fill:var(--mute)}
#lives .gh{font-size:13px;font-weight:800;letter-spacing:.02em}
#lives .now{stroke:var(--acc);stroke-width:1.5;stroke-dasharray:3 3}
#lives #lifecol{fill:var(--acc);fill-opacity:.09;stroke:var(--acc);stroke-opacity:.5;stroke-dasharray:4 3;pointer-events:none}
.lvkey{display:flex;flex-wrap:wrap;gap:16px;color:var(--mute);font-size:14px;margin-top:10px;align-items:center}
.lvkey svg{vertical-align:middle;margin-inline-end:6px}
.lvmiss{margin-top:14px;color:var(--mute);font-size:14px}
.lvmiss .chip{margin:3px}
</style>
<section class="view" id="v-lives">
<p class="lede">כל שורה היא חיים של אדם אחד, מהלידה ועד הפטירה. העבירו את העכבר על שורה כדי לראות מי עוד חי באותן שנים, ולחצו כדי לפתוח את הסיפור שלו. חלק שקוף ומקווקו הוא הערכה, לא שנה מתועדת.</p>
<div class="lvbar" role="group" aria-label="סדר השורות"><button id="lvLine" aria-pressed="true">לפי קו משפחה</button><button id="lvBirth" aria-pressed="false">לפי שנת לידה</button></div>
<div class="lvwrap"><svg id="lives" role="img" aria-label="ציר חיים של בני המשפחה"></svg></div>
<div class="lvkey" id="lvkey"></div>
<div class="lvmiss" id="lvmiss"></div>
</section>

'''

JS = r'''
/* ---------- lives (gantt) ---------- */
let lvMode='line';
function lvYears(s){if(!s)return{b:null,d:null,ba:false,da:false};const m=String(s).trim().match(/^(c\.|~)?\s*(\d{4})?\s*(?:[–-]\s*(c\.|~)?\s*(\d{4})?)?/);
 return{b:m&&m[2]?+m[2]:null,d:m&&m[4]?+m[4]:null,ba:!!(m&&m[1]),da:!!(m&&m[3])}}
function drawLives(){
 const P=D.people,NOW=new Date().getFullYear(),Y0=1820,Y1=2030;
 const kids={},evBy={};
 for(const[k,p]of Object.entries(P))for(const par of[p.father,p.mother])if(par)(kids[par]=kids[par]||[]).push(k);
 for(const e of D.events)for(const k of e.people||[])(evBy[k]=evBy[k]||[]).push(e);
 const brOf=(k,depth=0)=>{const p=P[k];if(!p||depth>6)return null;if(p.slot>=4)return branchOf(p.slot);if(p.slot===2)return'miller';if(p.slot===3)return'weiss';for(const c of kids[k]||[]){const b=brOf(c,depth+1);if(b)return b}return null};
 const ENDRX=/נולד|נולדה|נפטר|נפטרה|נהרג|נרצח|נרצחה|נקבר|נקברה/,ALIYA=/עולה|עולים|עלה|עלו|עלתה|מגיע|מגיעה|מגיעים|הגיע|הגיעו|היגר|היגרו/,ALIVE=/מפקד|רשום|רשומה|רשימת/;
 const genOf=(k,d=0)=>{const p=P[k];if(!p||d>6)return null;if(p.slot)return Math.floor(Math.log2(p.slot))+1;for(const c of kids[k]||[]){const g=genOf(c,d+1);if(g)return g+1}return null};
 const rows=[],miss=[];
 for(const[k,p]of Object.entries(P)){
  const y=lvYears(p.years);
  const kb=(kids[k]||[]).map(c=>lvYears(P[c].years).b).filter(Boolean);
  const alive=(evBy[k]||[]).filter(e=>ALIVE.test(e.title)).map(e=>+e.y).filter(Boolean);
  const ev=[...kb,...alive];
  const r={k,p,br:brOf(k),open:false,how:''};
  if(!y.b&&!y.d){
   if(!kb.length){miss.push(k);continue}
   r.b=Math.min(...kb)-28;r.d=Math.max(...ev)+15;r.from=null;r.to=null;r.how='אין שנים מתועדות; הפס משוער לפי שנות הלידה של הילדים';
  }else{
   r.b=y.b??(kb.length?Math.min(...kb)-28:y.d-70);
   r.from=y.b??(kb.length?Math.min(...kb):null);
   if(y.d){r.d=y.d;r.to=y.d}
   else if(p.living){r.d=NOW;r.to=NOW;r.open=true}
   else{const last=Math.max(r.b,...ev);r.to=last;r.d=Math.max(last,r.b+25)+12;r.how='שנת הפטירה לא ידועה; ידוע שחי ב־'+last}
   if(!y.b)r.how=(r.how?r.how+'; ':'')+'שנת הלידה משוערת'+(kb.length?' לפי הילד הראשון':'');
   if(r.from==null)r.from=r.to;
  }
  rows.push(r);
 }
 const ORDER=['miller','rokach','weiss','spiegel',null];
 let groups;
 if(lvMode==='line'){groups=ORDER.map(g=>({g,rows:rows.filter(r=>r.br===g).sort((a,c)=>a.b-c.b)})).filter(x=>x.rows.length)}
 else groups=[{g:'all',rows:rows.slice().sort((a,c)=>a.b-c.b)}];
 const W=1200,LBL=210,PADL=24,TOP=58,RH=36,GH=lvMode==='line'?30:0;
 const x=yv=>W-LBL-((yv-Y0)/(Y1-Y0))*(W-LBL-PADL);
 const nRows=groups.reduce((s,g)=>s+g.rows.length,0),H=TOP+nRows*RH+groups.length*GH+20;
 const svg=$('#lives');svg.setAttribute('viewBox',`0 0 ${W} ${H}`);
 let o='';
 const BANDS=[[1914,1918,'מלחמת העולם הראשונה'],[1941,1945,'השואה']];
 for(const[a,c,t]of BANDS)o+=`<rect class="band" x="${x(c)}" y="${TOP-14}" width="${x(a)-x(c)}" height="${H-TOP-6}"/><text class="bandt" x="${(x(a)+x(c))/2}" y="${TOP-18}" text-anchor="middle">${t}</text>`;
 for(let yv=Y0;yv<=Y1;yv+=10){o+=`<line class="grid" x1="${x(yv)}" x2="${x(yv)}" y1="${TOP-8}" y2="${H-10}" stroke-opacity="${yv%50?0.45:1}"/>`;if(yv%20===0)o+=`<text class="ax" x="${x(yv)}" y="22" text-anchor="middle">${yv}</text>`}
 o+=`<line class="now" x1="${x(1948)}" x2="${x(1948)}" y1="${TOP-8}" y2="${H-10}" style="stroke:var(--mute);stroke-dasharray:none;stroke-opacity:.6"/><text class="bandt" x="${x(1948)}" y="${H-1}" text-anchor="middle">1948</text>`;
 o+=`<line class="now" x1="${x(NOW)}" x2="${x(NOW)}" y1="${TOP-8}" y2="${H-10}"/><text class="bandt" x="${x(NOW)}" y="${H-1}" text-anchor="middle" style="fill:var(--acc)">היום</text>`;
 o+=`<rect id="lifecol" x="0" y="${TOP-8}" width="0" height="${H-TOP-2}" rx="3"/>`;
 let yy=TOP;
 for(const grp of groups){
  if(lvMode==='line'){const nm=grp.g?'קו '+BRN[grp.g]:'אחרים';o+=`<text class="gh" x="${W-12}" y="${yy+20}" direction="rtl" style="fill:${col(grp.g)}">${nm}</text><line x1="${PADL}" x2="${W-12-(nm.length*8+14)}" y1="${yy+15}" y2="${yy+15}" style="stroke:${col(grp.g)};stroke-opacity:.35"/>`;yy+=GH}
  for(const r of grp.rows){
   const c=col(r.br),cy=yy+RH/2,bh=14,gen=genOf(r.k);
   const xb=x(r.b),xd=x(r.d);
   const lead=r.p.status==='lead';
   let bar=`<rect x="${xd}" y="${cy-bh/2}" width="${xb-xd}" height="${bh}" fill="${c}" fill-opacity=".2" stroke="${c}" stroke-opacity=".7" stroke-dasharray="4 3" rx="3"/>`;
   if(r.from!=null&&r.to!=null&&r.to>=r.from)bar+=`<rect x="${x(r.to)}" y="${cy-bh/2}" width="${Math.max(3,x(r.from)-x(r.to))}" height="${bh}" fill="${c}" fill-opacity="${lead?.55:.9}" rx="3"${lead?` stroke="${c}" stroke-dasharray="4 3"`:''}/>`;
   if(r.open)bar+=`<path d="M${xd-1},${cy-bh/2-2} l-9,${bh/2+2} l9,${bh/2+2}z" fill="${c}" fill-opacity=".88"/>`;
   for(const e of evBy[r.k]||[]){const ey=+e.y;if(!ey||(ENDRX.test(e.title)&&(ey===r.b||ey===r.d))||ey<r.b-1||ey>r.d+1)continue;const ex=x(ey);
    const own=e.title.includes(r.p.name.split(' ')[0])||e.title.startsWith('משפחת');bar+=(ALIYA.test(e.title)&&own)?`<path d="M${ex},${cy-bh/2-5} l6,-9 l-12,0z" fill="var(--acc)" stroke="var(--bg)" stroke-width="1"><title>${e.y}: ${esc(e.title)}</title></path>`
     :`<circle cx="${ex}" cy="${cy}" r="4.5" fill="var(--bg)" stroke="${c}" stroke-width="2"><title>${e.y}: ${esc(e.title)}</title></circle>`}
   const yl=(r.p.years?esc(r.p.years):'שנים משוערות')+(gen?` · דור ${gen}`:'');
   const tip=`${r.p.name}${r.p.years?' · '+r.p.years:''}${r.how?' · '+r.how:''}${r.p.place?' · '+r.p.place:''}`;
   o+=`<g class="row" tabindex="0" role="button" data-k="${r.k}" data-b="${r.b}" data-d="${r.d}" aria-label="${esc(tip)}"><title>${esc(tip)}</title><rect class="hl" x="${PADL-8}" y="${yy+1}" width="${W-PADL}" height="${RH-2}" rx="6" fill="transparent"/>
    <text class="nm" x="${W-12}" y="${cy-2}" direction="rtl">${esc(r.p.name)}</text><text class="yr" x="${W-12}" y="${cy+13}" direction="rtl">${yl}</text>${bar}</g>`;
   yy+=RH;
  }
 }
 svg.innerHTML=o;fixBidi(svg);
 const lc=$('#lifecol');
 svg.querySelectorAll('.row').forEach(g=>{
  const on=()=>{const b=+g.dataset.b,d=+g.dataset.d;lc.setAttribute('x',x(d));lc.setAttribute('width',x(b)-x(d))};
  const off=()=>lc.setAttribute('width',0);
  g.addEventListener('mouseenter',on);g.addEventListener('focus',on);g.addEventListener('mouseleave',off);g.addEventListener('blur',off);
  const go=()=>{location.hash='#tree';openPerson(g.dataset.k)};
  g.addEventListener('click',go);g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}});
 });
 $('#lvkey').innerHTML=Object.entries(BRN).map(([b,n])=>`<span class="chip"><i style="background:${col(b)}"></i>קו ${n}</span>`).join('')+
  `<span><svg width="30" height="12"><rect x="1" y="1" width="28" height="10" rx="3" fill="var(--mute)" fill-opacity=".22" stroke="var(--mute)" stroke-dasharray="4 3"/></svg>הערכה</span>`+
  `<span><svg width="14" height="12"><path d="M7,11 l6,-9 l-12,0z" fill="var(--acc)"/></svg>עלייה או הגירה</span>`+
  `<span><svg width="14" height="14"><circle cx="7" cy="7" r="4.5" fill="var(--bg)" stroke="var(--mute)" stroke-width="2"/></svg>אירוע (העבירו את העכבר לפרטים)</span>`;
 $('#lvmiss').innerHTML=miss.length?`<span>בלי אף שנה ידועה, ולכן לא בציר: </span>${miss.map(pchip).join('')}`:'';
 bindOpen($('#lvmiss'));
}
function bindLives(){[['#lvLine','line'],['#lvBirth','birth']].forEach(([id,m])=>$(id).addEventListener('click',()=>{lvMode=m;$('#lvLine').setAttribute('aria-pressed',m==='line');$('#lvBirth').setAttribute('aria-pressed',m==='birth');drawLives()}))}
'''

def patch(path):
    s=open(path,encoding='utf-8').read()
    if 'id="v-lives"' in s:
        print('already', path); return
    a='<a href="#timeline">ציר זמן</a>'
    assert s.count(a)==1; s=s.replace(a,a+'<a href="#lives">ציר חיים</a>')
    a="const VIEWS=['tree','docs','timeline','places','story'];"
    assert s.count(a)==1; s=s.replace(a,"const VIEWS=['tree','docs','timeline','lives','places','story'];")
    a='<style>\n.mapwrap'
    assert s.count(a)==1; s=s.replace(a,CSS_SECTION+a)
    a="fetch('data.json').then(r=>r.json()).then(d=>{D=d;drawFan();drawDocs();drawTl();drawMap();drawStory();route()})"
    assert s.count(a)==1; s=s.replace(a,JS+"fetch('data.json').then(r=>r.json()).then(d=>{D=d;drawFan();drawDocs();drawTl();drawLives();bindLives();drawMap();drawStory();route()})")
    open(path,'w',encoding='utf-8').write(s); print('patched',path)
for p in sys.argv[1:]: patch(p)

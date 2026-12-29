'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const foundation=guide.foundation;
const chapters=[foundation,...parts.flatMap(p=>p.chs)], rows=c=>c.units.flatMap(u=>u.rows), lessons=chapters.flatMap(rows);
const role={intro:'数学基础',R:'研究主线',M:'量化 ML',T:'交易与做市',D:'衍生品定价'};
const escapeHTML=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const storageKey='quantzh.reader.2', day=86400000;
const chapterBy=id=>chapters.find(c=>c.n===id);
const core=chapters.filter(c=>c.role==='R');
const owners=new Map(), moved=new Map([['#reverse','#s3.3'],['#weeks','#hours']]);
const areas=['ch','quiz','code','work','drill','mock','lab'];
for(const c of chapters){
 for(const prefix of c===foundation?['ch','drill']:areas)owners.set(prefix+c.n,c);
 for(const r of rows(c))owners.set('s'+r.id,c);
}
const standalone=Object.fromEntries(guide.board.map((x,i)=>['board'+(i+4),x.title]));
standalone.audit='项目 A 评审清单';
// Old three-level lesson numbers and quiz keys are stable even after merging chapters.
const target=n=>Array.isArray(guide.legacy[n])?guide.legacy[n][0]:guide.legacy[n]||n;
const destination=n=>standalone[n]?'#'+n:'#ch'+n;
for(const [old,entry] of Object.entries(guide.legacy)){
 const id=target(old);
 for(const a of areas)moved.set('#'+a+old,standalone[id]?'#'+id:'#'+a+id);
 for(let i=0;i<6;i++){
   const k='#s'+old+'.'+(1+Math.floor(i/2))+'.'+(i%2+1);
   moved.set(k,standalone[id]?'#'+id:'#s'+id.replace(/^R/,'')+'.'+entry[1][i]);
 }
}
['p0','research','trading','evidence','evidence','research','portfolio','ml'].forEach((part,i)=>{
 if(i)moved.set('#p'+i,'#'+part)
});
const empty=()=>({done:{},pins:{},answers:{},notes:{},due:{},last:'R1',dark:matchMedia('(prefers-color-scheme: dark)').matches});
function migrate(old){
 const fresh=empty();
 if(typeof old.dark==='boolean')fresh.dark=old.dark;
 for(const field of ['done','pins'])for(const [id,value] of Object.entries(old[field]||{})){
   if(!value)continue;
   const hash=moved.get('#s'+id)||'#s'+id;
   if(hash.startsWith('#s')&&owners.has(hash.slice(1)))fresh[field][hash.slice(2)]=true;
   else if(standalone[hash.slice(1)])fresh[field][hash.slice(1)]=true;
 }
 for(const [n,text] of Object.entries(old.notes||{})){
   if(!text)continue;
   const id=target(n), previous=fresh.notes[id];
   fresh.notes[id]=(previous?previous+'\n\n':'')+'原第 '+n+' 章\n'+text;
 }
 for(const [n,date] of Object.entries(old.due||{})){
   const id=target(n);
   fresh.due[id]=Math.min(date,fresh.due[id]??date);
 }
 for(const c of chapters)for(const q of c.quiz){
   if(old.answers?.[q.key]!=null)fresh.answers[q.key]=old.answers[q.key];
 }
 fresh.last=target(String(old.last??1));
 fresh.started=moved.get(old.started)||old.started;
 return fresh;
}
let state=empty(), offline=false, timer;
try{
 const current=localStorage.getItem(storageKey), previous=!current&&localStorage.getItem('quantzh.reader.1');
 if(current)Object.assign(state,JSON.parse(current));
 else if(previous){state=migrate(JSON.parse(previous));localStorage.setItem(storageKey,JSON.stringify(state))}
}catch{offline=true}
function message(s){$('#flash').textContent=s;$('#flash').classList.add('show');clearTimeout(timer);timer=setTimeout(()=>$('#flash').classList.remove('show'),2500)}
function save(){try{localStorage.setItem(storageKey,JSON.stringify(state))}catch{offline=true;message('本次记录仅在当前页面有效，请导出笔记。')}}
function theme(){document.documentElement.classList.toggle('dark',!!state.dark)}
theme();
$('#theme').onclick=()=>{state.dark=!state.dark;theme();save()};
const hours=id=>guide.durations[id].join('–');
const count=c=>rows(c).filter(r=>state.done[r.id]).length;
const nDone=()=>lessons.filter(r=>state.done[r.id]).length;
const byId=id=>lessons.find(s=>s.id===id);

function href(h,t,cl=''){return `<a href="${h}" class="${cl}">${t}</a>`}
function head(k,t,p=''){return `<p class="kicker">${k}</p><h1>${t}</h1>${p?`<p class="deck">${p}</p>`:''}`}
function download(f,b64,t){return `<a class="download" download="${f}" href="data:application/octet-stream;base64,${b64}">↓　${t}</a>`}
const sublinks=c=>c===foundation?'<div class="jump"><a href="#ch0">数学基础</a><a href="#drill0">10 道经典题</a></div>':`<div class="jump">${href('#quiz'+c.n,'章前诊断')}${href('#lab'+c.n,'数值实验')}${href('#code'+c.n,'代码实现')}${href('#work'+c.n,'工作交付')}${href('#drill'+c.n,'变式练习')}${href('#mock'+c.n,'模拟面试')}</div>`;
function listItem(c){
 const k=count(c);
 return `<a class="item" href="#ch${c.n}"><span class="ord">${c.num}</span><span><strong>${c.title}</strong><small>${c.concept}　·　约 ${hours(c.n)} h</small></span><em>${role[c.role]}</em><span class="stat">${k===rows(c).length?'✓':k?k+'/'+rows(c).length:'→'}</span></a>`
}
function rail(){
 const done=nDone();
 return `<aside class="toc"><div class="progress"><div class="flex"><b>全书已读</b><span>${done} / ${lessons.length}</span></div><progress max="${lessons.length}" value="${done}"></progress></div><h4>主线与专题</h4>${parts.map(p=>href('#'+p.id,'<small>'+p.chs[0].num+'</small>'+p.title)).join('')}<hr>${href('#ch0','第 0 章 · 数学基础')+href('#roles','按岗位查找重点')+href('#hours','全书用时')+href('#board','概率白板题')}</aside>`
}
function home(){
 const last=chapterBy(state.last), has=!!state.started;
 const hero=`<div class="hero"><div>${head('QUANTITATIVE FINANCE　/　中文实战教材','量化研究，从一笔账开始','100 笔交易赢了 60 笔，为什么还亏钱？从一笔成交出发，做完选股、做市和模型评估三个项目。含练习与复习约 50–76 小时。')}<div class="actions">${href(has?state.started:'#ch0',has?'继续学习'+(last?' · '+last.num:'')+'　→':'从第 0 章开始　→','solid')+href('#routes','全书用时与路线','outline')}</div></div>
 <a class="teaser" href="#sample"><div class="flex"><small>实战试做　/　45 分钟</small><span>↗</span></div><div class="tiles" aria-hidden="true">${Array.from({length:21},(_,i)=>{let row=Math.floor(i/7),col=i%7;return '<i class="'+(col===3?'mid':col>=row&&col<row+5?'yes':'')+'"></i>'}).join('')}</div><b>100 个五日窗口，<br>真有 100 份独立证据吗？</b><small>第 4 章　·　复核一份回测周报</small></a></div>`;
 const opts={all:'全部',intro:'数学基础',R:'研究主线',M:'量化 ML',T:'交易与做市',D:'定价'};
 return `<div class="shell">${rail()}<div class="body">${hero}<div class="flex heading" id="index"><h2>章节目录</h2><span id="tally">8 章主线 · 5 章专题 · 数学基础</span></div>
 <div class="filters">${Object.entries(opts).map(([k,s])=>`<button data-group="${k}" aria-pressed="${k==='all'}">${s}</button>`).join('')}</div>
 <section class="part foundation" id="p0">${listItem(foundation)}</section>
 ${parts.map(p=>`<section class="part" id="${p.id}"><h3><small>${p.label}</small>${p.title}</h3><p>${p.sub}</p>${p.chs.map(listItem).join('')}</section>`).join('')}
</div></div>`;
}
function chapterNav(c){
 return `<aside class="toc chapter-toc">${href('#'+(parts.find(p=>p.chs.includes(c))?.id||'p0'),'←　返回目录')}<div class="pg"></div><div class="flex"><h4>第 ${c.num} 章</h4><select id="choose" aria-label="切换章节">${chapters.map(i=>`<option value="${i.n}" ${i.n===c.n?'selected':''}>${i.num} · ${i.title}</option>`).join('')}</select></div>
 ${(c===foundation?href('#ch0','本章导读'):href('#ch'+c.n,'岗位任务')+href('#quiz'+c.n,'章前诊断'))+c.units.map(u=>(u.title?`<div class="un">${u.id}　${u.title}</div>`:'')+u.rows.map(r=>href('#s'+r.id,r.id+' '+r.title)).join('')).join('')}
 <hr>${c===foundation?href('#drill0','经典课后题'):href('#lab'+c.n,'数值实验')+href('#code'+c.n,'动手实现')+href('#work'+c.n,'工作交付')+href('#drill'+c.n,'变式练习')+href('#mock'+c.n,'模拟面试')}</aside>`;
}
function quiz(c){
 return `<details class="diagnostic" id="quiz${c.n}"><summary>章前诊断 · 3 题</summary>
 ${c.quiz.map((q,i)=>`<div class="quiz" data-qi="${i}"><b>${i+1}.　${q.q}</b><div class="answers">${q.opts.map((opt,j)=>`<button data-opt="${j}"><span>${'ABC'[j]}</span>${opt}</button>`).join('')}</div><div class="feedback" aria-live="polite"></div></div>`).join('')}<button class="minor" data-retry="${c.n}">重做这三题</button></details>`
}
function feedback(c) {
 $$('.quiz').forEach((el,i)=>{
   const q=c.quiz[i],a=state.answers[q.key],done=a!=null;
   el.querySelectorAll('[data-opt]').forEach((btn,j)=>{
    btn.disabled=done;
    btn.classList.toggle('right',done&&j===q.correct);btn.classList.toggle('wrong',a===j&&a!==q.correct);
    btn.setAttribute('aria-pressed',String(a===j));
   });
   el.querySelector('.feedback').textContent=done?(a===q.correct?'答对了。':'正确答案为 '+ 'ABC'[q.correct]+'。')+q.ex:'';
 });
}
function note(c){
 return `<label for="note">用本章结果写下判断</label><textarea id="note" rows="5" placeholder="我的建议、关键数字、哪条假设改变会让我改主意……">${escapeHTML(state.notes[c.n]||'')}</textarea><div class="flex"><small>草稿保存在当前浏览器</small><button class="minor" data-export="${c.n}">导出本章记录 ↓</button></div>`
}
function pager(c){
 const track=chapters.filter(t=>t.role===c.role), i=track.indexOf(c);
 const end={intro:['#chR1','开始主线'],R:['#A','项目 A'],M:['#C','项目 C'],T:['#B','项目 B'],D:['#board','白板题']};
 const next=track[i+1]?['#ch'+track[i+1].n,'下一章']:end[c.role];
 return href(i?'#ch'+track[i-1].n:'#index',i?'← 上一章':'← 目录')+href('#ch'+c.n,'章首 ↑')+href(next[0],next[1]+' →','solid');
}
function drill(p,i,id=''){
 return `<div class="drill" ${id?'id="'+id+'"':''}><h3>${i+1}　${p.title}</h3><div class="text">${p.q}<details><summary>给我提示</summary>${p.hint}</details><details><summary>展开解答</summary>${p.ans}</details></div></div>`
}
function reader(c){
 const n=c.n,base=byId(c.base);
 const projectLink=({R3:href('#A','在项目 A 检验选股信号 →'),R4:href('#sample','复核模拟周报 →'),R5:href('#audit','查验冻结配置 →'),R8:href('#audit','评审项目 A 的配对结果 →')})[n]||'';
 return `<div class="shell"><div class="navwrap"><button id="chapMenu" aria-expanded="false">本章目录 ＋</button>${chapterNav(c)}</div>
 <article class="body paper" id="ch${n}">${head('第 '+c.num+' 章　/　'+role[c.role]+'　/　约 '+hours(c.n)+' 小时',c.title,c.concept)}
 ${n==='0'?`<div class="text">${c.opening}</div><div class="jump">${c.units.map(u=>href('#s'+u.rows[0].id,u.title)).join('')}${href('#drill0','经典课后题 ↓')}</div>`:`<p class="aside">回看　${href('#s'+base.id,base.id+' '+base.title)}</p>
 <div class="opening">${c.q}</div><details><summary>解题思路</summary>${c.why}</details>
 ${quiz(c)}`}
 ${c.units.map((u,i)=>`<section class="unit">${u.title?`<h2><small>${u.id}</small>${u.title}</h2>`:''}${u.rows.map(r=>`<section id="s${r.id}" class="topic"><div class="flex"><div class="label">${r.id}</div><button data-pin="${r.id}">收藏</button></div><h3>${r.question}</h3><div class="text">${r.body}</div><div class="finish"><button data-read="${r.id}">标记已读</button><a href="#ch${n}">章首 ↑</a></div></section>`).join('')}</section>`).join('')}
 ${n==='0'?'':`<section class="area" id="lab${n}">${labHTML(n)}</section>
 <section class="area" id="code${n}"><h2>动手实现</h2><div class="flex"><small>Python 3.10+ · 标准库</small>${download(c.filename,c.script,'下载代码')}</div><div class="text">${c.code}</div></section>
 <section class="area" id="work${n}"><h2>工作交付</h2><div class="task"><small>验收要求</small><p>${c.out}</p></div>${note(c)}<details><summary>查看交付示范</summary><div class="text">${c.job}</div></details>${projectLink}</section>`}
 <section class="area" id="drill${n}"><h2>${n==='0'?'经典课后题':'变式练习'}</h2>${c.extra.map((p,i)=>drill(p,i)).join('')}</section>
 ${n==='0'?'':`<section class="area" id="mock${n}"><h2>模拟面试</h2><p>${c.ask}</p><details><summary>查看追问解析与英文示范</summary><div class="text">${c.mock}</div></details></section>`}
 <section class="task schedule"><b>下次复习</b><p class="aside">在「我的复习」查看计划。</p><div class="filters">${[1,3,7,30].map(x=>`<button data-days="${x}">${x} 天后</button>`).join('')}</div><p id="when"></p></section>
 <div class="pager">${pager(c)}</div>
 </article></div>`
}
function progress(c){
 const text=count(c)+' / '+rows(c).length;
 $('.pg').innerHTML='<div class="flex"><small>本章已读</small><span>'+text+'</span></div><progress max="'+rows(c).length+'" value="'+count(c)+'"></progress>';
 for(const type of ['read','pin']){
   $$('[data-'+type+']').forEach(b=>{
     const yes=!!state[type==='read'?'done':'pins'][b.dataset[type]];
     b.setAttribute('aria-pressed',String(yes));b.textContent=type==='read'?(yes?'✓ 已读':'标记已读'):(yes?'★ 已收藏':'☆ 收藏');
   })
 }
 $('#when').textContent=state.due[c.n]?'下次计划　'+new Date(state.due[c.n]).toLocaleDateString('zh-CN'):'';
}
function setReader(c){
 feedback(c); progress(c);if(c!==foundation)mountLab(c.n);
 if($('#note'))$('#note').oninput=e=>{state.notes[c.n]=e.target.value;save()};
 $('#choose').onchange=e=>{location.hash='ch'+e.target.value};
 $('#chapMenu').onclick=e=>{let v=$('.navwrap').classList.toggle('opened');e.target.setAttribute('aria-expanded',v);e.target.textContent=v?'收起目录 −':'本章目录 ＋'};
 $$('pre').forEach(el=>{
   const b=document.createElement('button');b.className='copy';b.textContent='复制代码';
   b.onclick=async()=>{try{await navigator.clipboard.writeText(el.innerText);message('已复制')}catch{const range=document.createRange();range.selectNodeContents(el);getSelection().removeAllRanges();getSelection().addRange(range);message('已选中，请按复制键')}};
   el.before(b)
 })
}
function layout(title,body,sub=''){
 return `<div class="shell">${rail()}<article class="body paper">${head('QUANT　/　学习中心',title,sub)}${body}</article></div>`
}
function guidePage(id,title){
 return `<section class="area" id="${id}"><h2>${title}</h2><div class="text">${guide[id]}</div></section>`
}
function routePage(){
 return layout('全书用时与学习路线',`<div class="jump">${href('#hours','全书用时')+href('#first','阅读顺序')+href('#method','项目用时与练法')+href('#roles','岗位重点')}</div>
 <div class="route-content">${guidePage('hours','全书用时估算')+guidePage('first','从第一笔成交到三个项目')+guidePage('method','三个项目的用时与练法')+guidePage('roles','按目标岗位调整顺序')}</div>`)
}
function projectPage(){
 return layout('实战项目',`<p class="deck">周报已计入第 4 章。沿用章内记录，三个项目还需约 12–18.5 小时。${href("#method","查看项目用时明细 →")}</p>
 <div class="jump">${href('#sample','45 分钟试做')+href('#A','A · 选股')+href('#B','B · 做市')+href('#C','C · 模型可靠性')+href('#audit','评审清单')}</div>
 ${guidePage('sample','复核周报 · 第 4 章练习')}<details id="solution"><summary>核对评审意见与下载参考程序</summary><div class="text">${guide.solution}</div></details>${href('#s4.4','回第 4 章核对推导 →')}
 ${['A','B','C'].map((k,i)=>`<section class="area" id="${k}"><h2>${k}　${['复核一条选股信号','回放做市商的订单流','检验模型的可靠性'][i]}<small>约 ${hours(k)} h</small></h2><div class="text">${i===0?guide.project:guide[k]}</div>
 ${download(k+'.py',files[k+'.py'],'下载项目 '+k+' · Python')}<details><summary>查看交付示范与模拟结果</summary><div class="text">${guide['result'+k]||''}</div></details>
 <div class="jump">${k==='A'?href('#audit','评审清单'):''}${href(['#chM1','#chD1','#chT1'][i],['接着读 M1 · 模型比较 →','接着读 D1 · 期权复制 →','接着读 T1 · 订单簿 →'][i])}</div></section>`).join('')}
 ${guidePage('audit','项目 A · 交付前自己审一遍')}`)
}
function practice(){
 return layout('练习与模拟面试',`<div class="jump">${href('#sample','45 分钟试做')+href('#board','概率白板题')+href('#interview','项目深挖')+href('#review','查看错题')}</div>
 ${chapters.map(c=>`<div class="exercise"><strong>${c.num}　${c.title}</strong><small>${c===foundation?'从回本涨幅到最小方差组合，复习五组基础概念。':c.ask}</small>${sublinks(c)}</div>`).join('')}
 <section class="area" id="board"><h2>概率白板题<small>约 ${hours("board")} h</small></h2>${guide.board.map((p,i)=>drill(p,i,'board'+(i+4))).join('')}</section>
 ${guidePage('interview','项目汇报与追问 · 约 '+hours('interview')+' 小时')}`,'准备笔试时练基础题、诊断和白板题。准备技术面时，从一段能运行的代码讲到一个能被反驳的结论。')
}
function review(){
 const entries=Object.entries(state.due).sort((a,b)=>a[1]-b[1]);
 const wrong=chapters.flatMap(c=>c.quiz.flatMap((q,i)=>{const answer=state.answers[q.key];return answer!=null&&q.correct!==answer?[href('#quiz'+c.n,c.num+'　'+q.q,'record')]:[]}));
 const pins=lessons.filter(r=>state.pins[r.id]).map(r=>href('#s'+r.id,r.id+'　'+r.question,'record'));
 const notes=chapters.filter(c=>state.notes[c.n]).map(c=>href('#work'+c.n,c.num+'　'+c.title,'record'));
 for(const [id,label] of Object.entries(standalone)){
   if(state.pins[id])pins.push(`<div class="record flex">${href('#'+id,label)}<button data-unpin="${id}" class="minor">取消收藏</button></div>`);
   if(state.notes[id])notes.push(`<details><summary>${label} · 旧版笔记</summary><p class="old-note">${escapeHTML(state.notes[id])}</p>${href('#'+id,'回到题目 →')}</details>`);
 }
 const block=(t,arr,emp)=>`<h2>${t} <small>${arr.length}</small></h2>${arr.join('')||'<p class="aside">'+emp+'</p>'}`;
 const planned=entries.map(([n,time])=>`<div class="flex record">${href(destination(n),(time<=Date.now()?'到期　':new Date(time).toLocaleDateString('zh-CN')+'　')+(chapterBy(n)?.title||standalone[n]))}<button class="minor" data-clear="${n}">完成复习</button></div>`);
 return layout('我的复习',`<div class="task"><b>${nDone()} / ${lessons.length} 小节已读　·　已答 ${Object.keys(state.answers).length} 题</b><progress max="${lessons.length}" value="${nDone()}"></progress>
 <p>${offline?'浏览器禁止持久保存。请在离开页面前导出报告。':'进度、答题与笔记仅保存在当前浏览器，清除站点数据或换设备后不会同步。'}</p><div class="actions">${href(state.started||'#ch0','继续学习','solid')}<button class="outline" data-export="all">导出全部记录</button></div></div>
 ${block('复习计划',planned,'在每章末尾选择下一次复习间隔。')+block('错题',wrong,'暂时没有错题。进入章前诊断即可开始。')+block('收藏',pins,'点小节标题旁的星号保存。')+block('交付草稿',notes,'在工作交付区写下你的意见。')}`)
}
function report(id){
 let s='# Quant 求职实战 · 学习记录\n\n';
 for(const c of chapters){
   if(id!=='all'&&c.n!==id)continue;
   s+='## '+c.num+'　'+c.title+'\n\n'+(c===foundation?'':'验收要求　'+c.out+'\n\n');
   for(const r of rows(c))s+='- ['+(state.done[r.id]?'x':' ')+'] '+(state.pins[r.id]?'★ ':'')+r.id+' '+r.question+'\n';
   s+='\n';
   c.quiz.forEach((q,i)=>{const a=state.answers[q.key];if(a!=null)s+='- '+q.q+'　我的回答　'+q.opts[a]+'　'+(a===q.correct?'✓':'✗ 正解　'+q.opts[q.correct])+'\n'});
   if(c!==foundation)s+='\n### 我的交付意见\n\n'+(state.notes[c.n]||'尚未填写')+'\n\n面试追问　'+c.ask+'\n\n';
   if(state.due[c.n])s+='下次复习　'+new Date(state.due[c.n]).toLocaleDateString('zh-CN')+'\n\n';
 }
 if(id==='all')for(const [key,title] of Object.entries(standalone)){
   if(state.notes[key]||state.pins[key]||state.due[key]||state.done[key]){
     s+='## '+title+'\n\n'+(state.done[key]?'已读　':'')+(state.pins[key]?'★ 收藏':'')+'\n\n'+(state.notes[key]||'')+'\n\n';
     if(state.due[key])s+='下次复习　'+new Date(state.due[key]).toLocaleDateString('zh-CN')+'\n\n';
   }
 }
 const url=URL.createObjectURL(new Blob([s],{type:'text/markdown;charset=utf-8'})),a=document.createElement('a');
 a.href=url;a.download='Quant-'+id+'.md';a.click();setTimeout(()=>URL.revokeObjectURL(url),1500)
}
const search=$('#search'),input=$('#keywords');
let indexCache;
function showResults(){
 if(!indexCache){
   const div=document.createElement('div');
   indexCache=chapters.flatMap(c=>rows(c).map(r=>{
     div.innerHTML=r.body;
     const text=(div.textContent||'').replace(/\s+/g,' ');
     return [r,(c.num+' 第'+c.n.replace(/^R/,'')+'章 '+role[c.role]+' '+c.title+' '+c.concept+' '+r.id+' '+r.title+' '+text).toLowerCase(),text]
   }))
 }
 const terms=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=indexCache.filter(([r,t])=>terms.length?terms.every(w=>t.includes(w)):core.some(c=>rows(c)[0]===r));
 $('#results').innerHTML='<small>'+(terms.length?matches.length+' 个相关小节':'研究主线 · 各章首节')+'</small>'+matches.map(([r,,body])=>{
   const k=Math.max(0,body.toLowerCase().indexOf(terms[0])-20);
   return href('#s'+r.id,escapeHTML(r.id+'　'+r.question)+'<small>'+escapeHTML(body.slice(k,k+72))+'…</small>','record')
 }).join('');
}
function openSearch(){showResults();if(!search.open)search.showModal();input.focus();input.select()}
$('#find').onclick=openSearch;$('#close').onclick=()=>search.close();input.oninput=showResults;
input.onkeydown=e=>{if(e.key==='Enter')$('#results a')?.click()};
let active='',chapter=null;
function focusSection(key){
 const el=document.getElementById(key);
 if(el?.tagName==='DETAILS')el.open=true;
 if(el)el.scrollIntoView({block:'start'});else scrollTo(0,0);
}
function navigate(){
 if(moved.has(location.hash))history.replaceState(history.state,'',moved.get(location.hash));
 const key=location.hash.slice(1)||'home';
 let group='home';
 chapter=owners.get(key)||null;
 if(chapter)group='ch'+chapter.n;
 else if(['first','routes','hours','method','roles'].includes(key))group='routes';
 else if(['project','sample','solution','A','B','C','audit'].includes(key))group='project';
 else if(['practice','interview','board'].includes(key)||Object.hasOwn(standalone,key))group='practice';
 else if(key==='review')group='review';
 if(active!==group||group==='home'||group==='review'){
  $('#main').innerHTML=chapter?reader(chapter):({home,review,routes:routePage,project:projectPage,practice})[group]();
  if(chapter)setReader(chapter);
  active=group;
 }
 if(chapter){
   state.last=chapter.n;state.started=location.hash;save();
   $('.navwrap').classList.remove('opened');$('#chapMenu').textContent='本章目录 ＋';$('#chapMenu').setAttribute('aria-expanded','false');
   $$('.chapter-toc a').forEach(a=>a.classList.toggle('current',a.hash===location.hash));
 }
 document.title=(chapter?chapter.title:$('#main h1').textContent)+' · Quant 求职实战';
 $$('nav a').forEach(a=>a.classList.toggle('current',a.hash==='#'+(chapter?'home':group)));
 if(key==='main')$('#main').focus();
 requestAnimationFrame(()=>focusSection(key));
}
document.addEventListener('click',e=>{
 const a=e.target.closest('a[href^="#"]');
 if(a&&a.hash==='#main'){e.preventDefault();$('#main').focus();return}
 if(a&&!(e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)){
   if(search.open)search.close();
   if(a.hash===location.hash){e.preventDefault();navigate()}
   return;
 }
 const b=e.target.closest('button');if(!b)return;
 const d=b.dataset;
 if(d.group){
   let total=0;
   $$('.part').forEach(el=>{
    el.querySelectorAll('.item').forEach(row=>{
     const c=owners.get(row.hash.slice(1));
     row.hidden=!(d.group==='all'||d.group===c.role);
     if(!row.hidden)total++;
    });
    el.hidden=!el.querySelector('.item:not([hidden])');
   });
   $$('.filters button').forEach(t=>t.setAttribute('aria-pressed',String(t===b)));
   $('#tally').textContent=total+' 章';
 }else if(d.export){report(d.export)}
 else if(d.unpin){delete state.pins[d.unpin];save();navigate()}
 else if(d.clear){delete state.due[d.clear];save();navigate()}
 else if(chapter){
   const c=chapter;
   if(d.opt!=null){state.answers[c.quiz[b.closest('.quiz').dataset.qi].key]=Number(d.opt);feedback(c)}
   else if(d.retry){c.quiz.forEach(q=>delete state.answers[q.key]);feedback(c);focusSection('quiz'+c.n)}
   else if(d.pin||d.read){
    const key=d.pin||d.read,dict=d.pin?state.pins:state.done;
    if(dict[key])delete dict[key];else dict[key]=true;progress(c);
   }else if(d.days){state.due[c.n]=Date.now()+day*Number(d.days);progress(c);message('已安排复习')}
   else return;
   save();
 }
});
document.addEventListener('keydown',e=>{
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch();return}
 if(search.open||e.target.matches('textarea,input,button,select')||e.altKey||e.metaKey||e.ctrlKey)return;
 if(e.key==='/'){e.preventDefault();openSearch()}
 if(chapter&&e.key==='ArrowLeft')location.hash=$('.pager a:first-child').hash;
 if(chapter&&e.key==='ArrowRight')location.hash=$('.pager a:last-child').hash;
});
if('scrollRestoration' in history)history.scrollRestoration='manual';
window.addEventListener('hashchange',navigate);navigate();

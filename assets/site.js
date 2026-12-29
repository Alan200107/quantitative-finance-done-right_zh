'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const foundation=guide.foundation, catalog=[{id:0,chs:[foundation]},...parts];
const chapters=catalog.flatMap(p=>p.chs), rows=c=>c.units.flatMap(u=>u.rows), lessons=chapters.flatMap(rows);
const role={intro:'数学基础',A:'量化研究',B:'交易与做市',C:'量化 ML',D:'定价选修'};
const titles=['交易与概率','路径与风险','统计证据','回归与时序','数据与持仓','成交与回测','岗位专项'];
const escapeHTML=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const storageKey='quantzh.reader.1', day=86400000;
const empty=()=>({done:{},pins:{},answers:{},notes:{},due:{},last:1,dark:matchMedia('(prefers-color-scheme: dark)').matches});
let state=empty(), offline=false, timer;
try{Object.assign(state,JSON.parse(localStorage.getItem(storageKey)||'{}'))}catch{offline=true}
// Preserve old links and saved progress when two neighboring lessons become one.
const moved=new Map([['#reverse','#s13.2.2']]);
for(const r of lessons)for(const old of r.merged||[]){
 moved.set('#s'+old,'#s'+r.id);
 for(const field of ['done','pins']){
  if(state[field][old])state[field][r.id]=true;
  delete state[field][old];
 }
}
if(moved.has(state.started))state.started=moved.get(state.started);
function message(s){$('#flash').textContent=s;$('#flash').classList.add('show');clearTimeout(timer);timer=setTimeout(()=>$('#flash').classList.remove('show'),2500)}
function save(){try{localStorage.setItem(storageKey,JSON.stringify(state))}catch{offline=true;message('本次记录仅在当前页面有效，请导出笔记。')}}
function theme(){document.documentElement.classList.toggle('dark',!!state.dark)}
theme();
$('#theme').onclick=()=>{state.dark=!state.dark;theme();save()};
const chapterBy=id=>chapters[Number(id)], count=c=>rows(c).filter(r=>state.done[r.id]).length;
const nDone=()=>lessons.filter(r=>state.done[r.id]).length;
const byId=id=>lessons.find(s=>s.id===id);
const first=c=>rows(c).find(r=>r.star);
function href(h,t,cl=''){return `<a href="${h}" class="${cl}">${t}</a>`}
function head(k,t,p=''){return `<p class="kicker">${k}</p><h1>${t}</h1>${p?`<p class="deck">${p}</p>`:''}`}
function download(f,b64,t){return `<a class="download" download="${f}" href="data:application/octet-stream;base64,${b64}">↓　${t}</a>`}
const sublinks=c=>c.n===0?'<div class="jump"><a href="#ch0">数学基础</a><a href="#drill0">10 道经典题</a></div>':`<div class="jump">${href('#quiz'+c.n,'章前诊断')}${href('#lab'+c.n,'数值实验')}${href('#code'+c.n,'代码实现')}${href('#work'+c.n,'工作交付')}${href('#drill'+c.n,'变式练习')}${href('#mock'+c.n,'模拟面试')}</div>`;
function listItem(c){
 const k=count(c);
 return `<a class="item" href="#ch${c.n}"><span class="ord">${c.num}</span><span><strong>${c.title}</strong><small>${c.concept}</small></span><em>${role[c.role]}</em><span class="stat">${k===rows(c).length?'✓':k?k+'/'+rows(c).length:first(c)?'★':'→'}</span></a>`
}
function rail(active=''){
 return `<aside class="toc"><div class="progress"><div class="flex"><b>阅读进度</b><span>${nDone()} / ${lessons.length}</span></div><progress max="${lessons.length}" value="${nDone()}"></progress></div><h4>全书目录</h4>${href('#ch0','<small>00</small>数学基础')}${parts.map((p,i)=>href('#p'+p.id,'<small>0'+p.id+'</small>'+titles[i],active===p.id?'current':'')).join('')}<hr>${href('#first','★　首轮 12 项')+href('#weeks','12 周交付计划')+href('#sample','45 分钟试做')}</aside>`
}
function home(){
 const last=chapterBy(state.last)||chapters[0], has=!!state.started;
 const hero=`<div class="hero"><div>${head('QUANTITATIVE FINANCE　/　中文实战教材','量化研究，从一笔账开始','100 笔交易赢了 60 笔，为什么还亏钱？从一笔成交开始，学会核对损益、检验信号和评估模型。')}<div class="actions">${href(has?state.started:'#ch0',has?'继续学习 · 第 '+last.num+' 章　→':'从第 0 章开始　→','solid')+href('#routes','按岗位选择路线','outline')}</div></div>
 <a class="teaser" href="#sample"><div class="flex"><small>实战试做　/　45 分钟</small><span>↗</span></div><div class="tiles" aria-hidden="true">${Array.from({length:21},(_,i)=>{let row=Math.floor(i/7),col=i%7;return '<i class="'+(col===3?'mid':col>=row&&col<row+5?'yes':'')+'"></i>'}).join('')}</div><b>100 个五日窗口，<br>真有 100 份独立证据吗？</b><small>第 11 章　·　复核一份回测周报</small></a></div>`;
 const opts=['全部章节','首轮必做',...['A','B','C','D'].map(key=>role[key])];
 return `<div class="shell">${rail()}<div class="body">${hero}<div class="flex heading" id="index"><h2>章节目录</h2><span id="tally">共 ${chapters.length} 章　·　${lessons.length} 小节</span></div>
 <div class="filters">${opts.map((s,i)=>`<button data-group="${['all','star','A','B','C','D'][i]}" aria-pressed="${i===0}">${s}</button>`).join('')}</div>
 <section class="part foundation" id="p0">${listItem(foundation)}</section>
 ${parts.map(p=>`<section class="part" id="p${p.id}"><h3><small>第${'一二三四五六七'[p.id-1]}篇</small>${p.title}</h3><p>${p.sub}</p>${p.chs.map(listItem).join('')}</section>`).join('')}</div></div>`;
}
function chapterNav(c){
 return `<aside class="toc chapter-toc">${href('#p'+(Math.ceil(c.n/4)),'←　返回本篇目录')}<div class="pg"></div><div class="flex"><h4>第 ${c.num} 章</h4><select id="choose" aria-label="切换章节">${chapters.map(i=>`<option value="${i.n}" ${i.n===c.n?'selected':''}>${i.num} · ${i.title}</option>`).join('')}</select></div>
 ${(c.n===0?href('#ch0','本章导读'):href('#ch'+c.n,'岗位任务')+href('#quiz'+c.n,'章前诊断'))+c.units.map(u=>`<div class="un">${u.id}　${u.title}</div>`+u.rows.map(r=>href('#s'+r.id,(r.star?'★ ':'')+r.title)).join('')).join('')}
 <hr>${c.n===0?href('#drill0','经典课后题'):href('#lab'+c.n,'数值实验')+href('#code'+c.n,'动手实现')+href('#work'+c.n,'工作交付')+href('#drill'+c.n,'变式练习')+href('#mock'+c.n,'模拟面试')}</aside>`;
}
function quiz(c){
 return `<details class="diagnostic" id="quiz${c.n}"><summary>章前诊断 · 3 题</summary>
 ${c.quiz.map((q,i)=>`<div class="quiz" data-qi="${i}"><b>${i+1}.　${q.q}</b><div class="answers">${q.opts.map((opt,j)=>`<button data-opt="${j}"><span>${'ABC'[j]}</span>${opt}</button>`).join('')}</div><div class="feedback" aria-live="polite"></div></div>`).join('')}<button class="minor" data-retry="${c.n}">重做这三题</button></details>`
}
function feedback(c) {
 $$('.quiz').forEach((el,i)=>{
   const k=c.n+'-'+i,q=c.quiz[i],a=state.answers[k],done=a!=null;
   el.querySelectorAll('[data-opt]').forEach((btn,j)=>{
    btn.disabled=done;
    btn.classList.toggle('right',done&&j===q.correct);btn.classList.toggle('wrong',a===j&&a!==q.correct);
    btn.setAttribute('aria-pressed',String(a===j));
   });
   el.querySelector('.feedback').textContent=done?(a===q.correct?'答对了。':'正确答案为 '+ 'ABC'[q.correct]+'。')+q.ex:'';
 });
}
function note(c){
 return `<label for="note">写下你的交付意见</label><textarea id="note" rows="5" placeholder="我的建议、关键数字、哪条假设改变会让我改主意……">${escapeHTML(state.notes[c.n]||'')}</textarea><div class="flex"><small>草稿保存在当前浏览器</small><button class="minor" data-export="${c.n}">导出本章报告 ↓</button></div>`
}
// 每一章按固定小节号回查，改动目录顺序不影响跳转。
const reviewTopics={
  1:'0.1.1',2:'0.2.1',3:'0.2.2',4:'0.5.1',5:'0.2.2',6:'0.2.2',7:'0.2.2',
  8:'0.3.1',9:'0.5.1',10:'0.3.2',11:'0.3.2',12:'0.2.1',13:'0.4.1',14:'0.4.2',
  15:'0.1.2',16:'0.3.1',17:'0.2.2',18:'0.2.2',19:'0.3.1',20:'0.5.2',21:'0.1.1',
  22:'0.5.1',23:'0.1.2',24:'0.3.2',25:'0.4.1',26:'0.2.2',27:'0.2.1',28:'0.4.1'
};
function reader(c){
 const n=c.n;
 const base=byId(reviewTopics[n]);
 const projectLink=n===11?href('#sample','复核这份模拟周报 →'):
  n===13?href('#s19.2.1','用同一张表选股 →'):
  n===19?href('#A','在项目 A 检验选股信号 →'):
  n===24?href('#A','对照项目 A 的评审报告 →'):
  n===25||n===26?href('#C','在项目 C 复核模型 →'):
  n===27?href('#B','在项目 B 回放订单流 →'):'';
 return `<div class="shell"><div class="navwrap"><button id="chapMenu" aria-expanded="false">本章目录 ＋</button>${chapterNav(c)}</div>
 <article class="body paper" id="ch${n}">${head('第 '+c.num+' 章　/　'+role[c.role],c.title,c.concept)}
 ${n===0?`<div class="text">${c.opening}</div><div class="jump">${c.units.map(u=>href('#s'+u.rows[0].id,u.title)).join('')}${href('#drill0','经典课后题 ↓')}</div>`:`<p class="aside">回看　${href('#s'+base.id,base.id+' '+base.title)}${c.related?'　·　'+href('#s'+c.related,c.related+' '+byId(c.related).title):''}</p>
 <div class="opening">${c.q}</div><details><summary>解题思路</summary>${c.why}</details>
 ${quiz(c)}`}
 ${c.units.map((u,i)=>`<section class="unit"><h2><small>${u.id}</small>${u.title}</h2>${u.rows.map(r=>`<section id="s${r.id}" class="topic"><div class="flex"><div class="label">${r.id}　/　${r.tag}${r.star?'　★ 首轮':''}</div><button data-pin="${r.id}">收藏</button></div><h3>${r.question}</h3><div class="text">${r.body}</div><div class="finish"><button data-read="${r.id}">标记已读</button><a href="#ch${n}">章首 ↑</a></div></section>`).join('')}</section>`).join('')}
 ${n===0?'':`<section class="area" id="lab${n}">${labHTML(n)}</section>
 <section class="area" id="code${n}"><h2>动手实现</h2><div class="flex"><small>Python 3　·　标准库</small>${download(c.num+'.py',c.script,'下载代码')}</div><div class="text">${c.code}</div></section>
 <section class="area" id="work${n}"><h2>工作交付</h2><div class="task"><small>验收要求</small><p>${c.out}</p></div>${note(c)}<details><summary>查看交付示范</summary><div class="text">${c.job}</div></details>${projectLink}</section>`}
 <section class="area" id="drill${n}"><h2>${n===0?'经典课后题':'变式练习'}</h2>${c.extra.map((p,i)=>`<div class="drill"><h3>${i+1}　${p.title}</h3><div class="text">${p.q}<details><summary>给我提示</summary>${p.hint}</details><details><summary>展开解答</summary>${p.ans}</details></div></div>`).join('')}</section>
 ${n===0?'':`<section class="area" id="mock${n}"><h2>模拟面试</h2><p>${c.ask}</p><details><summary>查看追问解析与英文示范</summary><div class="text">${c.mock}</div></details></section>`}
 <section class="task schedule"><b>下次复习</b><p class="aside">在「我的复习」查看计划。</p><div class="filters">${[1,3,7,30].map(x=>`<button data-days="${x}">${x} 天后</button>`).join('')}</div><p id="when"></p></section>
 <div class="pager">${href(n===0?'#home':'#ch'+(n-1),n===0?'← 目录':'← 上一章')+href('#ch'+n,'章首 ↑')+href(n===28?'#review':'#ch'+(n+1),n===28?'我的复习 →':'下一章 →','solid')}</div>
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
 feedback(c); progress(c);if(c.n!==0)mountLab(c.n);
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
 return layout('选择你的学习路线',`<div class="jump">${href('#ch0','第 0 章 · 数学基础')+href('#first','首轮 12 项')+href('#roles','岗位方向')+href('#weeks','12 周安排')+href('#method','每章练法')}</div>`+guidePage('first','首轮 12 项')+guidePage('roles','按目标岗位选读')+guidePage('weeks','12 周交付计划')+guidePage('method','怎样学完一章'),'先选一条岗位路线，遇到不熟的公式再回第 0 章。')
}
function projectPage(){
 return layout('实战项目',`<p class="deck">先把任务当作独立作业。写下预判和交付标准，完成后再下载参考代码核对。所有结果都基于模拟数据。</p>
 <div class="jump">${href('#sample','45 分钟试做')+href('#A','A · 选股')+href('#B','B · 做市')+href('#C','C · 模型可靠性')}</div>
 ${guidePage('sample','试做 · 复核周报的误差条')}<details id="solution"><summary>核对评审意见与下载参考程序</summary><div class="text">${guide.solution}</div></details>
 ${['A','B','C'].map((k,i)=>`<section class="area" id="${k}"><h2>${k}　${['复核一条选股信号','回放做市商的订单流','检验模型的可靠性'][i]}</h2><div class="text">${i===0?guide.project:guide[k]}</div>
 <details><summary>查看交付示范与下载代码</summary><div class="text">${guide['result'+k]||''}</div>${download(k+'.py',files[k+'.py'],'下载项目 '+k+' · Python')}</details></section>`).join('')}
`)
}
function practice(){
 return layout('练习与模拟面试',`<div class="jump">${href('#sample','45 分钟试做')+href('#interview','项目深挖')+href('#review','查看错题')}</div>
 ${chapters.map(c=>`<div class="exercise"><strong>${c.num}　${c.title}</strong><small>${c.n===0?'从回本涨幅到最小方差组合，复习五组基础概念。':c.ask}</small>${sublinks(c)}</div>`).join('')}
 ${guidePage('interview','把项目讲成工作汇报')}`,'从 10 道基础题、84 道诊断、56 道变式和 28 组面试追问中选取一项。先独立作答，再与解析比较。')
}
function review(){
 const entries=Object.entries(state.due).sort((a,b)=>a[1]-b[1]);
 const wrong=chapters.flatMap(c=>c.quiz.flatMap((q,i)=>{const answer=state.answers[c.n+'-'+i];return answer!=null&&q.correct!==answer?[href('#quiz'+c.n,c.num+'　'+q.q,'record')]:[]}));
 const pins=lessons.filter(r=>state.pins[r.id]).map(r=>href('#s'+r.id,r.id+'　'+r.question,'record'));
 const notes=chapters.filter(c=>state.notes[c.n]).map(c=>href('#work'+c.n,c.num+'　'+c.title,'record'));
 const block=(t,arr,emp)=>`<h2>${t} <small>${arr.length}</small></h2>${arr.join('')||'<p class="aside">'+emp+'</p>'}`;
 const planned=entries.map(([n,time])=>`<div class="flex record">${href('#ch'+n,(time<=Date.now()?'到期　':new Date(time).toLocaleDateString('zh-CN')+'　')+chapterBy(n).title)}<button class="minor" data-clear="${n}">完成复习</button></div>`);
 return layout('我的复习',`<div class="task"><b>${nDone()} / ${lessons.length} 小节已读　·　已答 ${Object.keys(state.answers).length} 题</b><progress max="${lessons.length}" value="${nDone()}"></progress>
 <p>${offline?'浏览器禁止持久保存。请在离开页面前导出报告。':'进度、答题与笔记仅保存在当前浏览器，清除站点数据或换设备后不会同步。'}</p><div class="actions">${href(state.started||'#ch0','继续学习','solid')}<button class="outline" data-export="all">导出全部记录</button></div></div>
 ${block('复习计划',planned,'在每章末尾选择下一次复习间隔。')+block('错题',wrong,'暂时没有错题。进入章前诊断即可开始。')+block('收藏',pins,'点小节标题旁的星号保存。')+block('交付草稿',notes,'在工作交付区写下你的意见。')}`)
}
function report(id){
 let s='# Quant 求职实战 · 学习记录\n\n';
 for(const c of chapters){
   if(id!=='all'&&c.n!==+id)continue;
   s+='## '+c.num+'　'+c.title+'\n\n'+(c.n===0?'':c.work+'\n\n验收要求　'+c.out+'\n\n');
   for(const r of rows(c))s+='- ['+(state.done[r.id]?'x':' ')+'] '+(state.pins[r.id]?'★ ':'')+r.id+' '+r.question+'\n';
   s+='\n';
   c.quiz.forEach((q,i)=>{const a=state.answers[c.n+'-'+i];if(a!=null)s+='- '+q.q+'　我的回答　'+q.opts[a]+'　'+(a===q.correct?'✓':'✗ 正解　'+q.opts[q.correct])+'\n'});
   if(c.n!==0)s+='\n### 我的交付意见\n\n'+(state.notes[c.n]||'尚未填写')+'\n\n面试追问　'+c.ask+'\n\n';
   if(state.due[c.n])s+='下次复习　'+new Date(state.due[c.n]).toLocaleDateString('zh-CN')+'\n\n';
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
     return [r,(c.num+' 第'+c.n+'章 '+c.title+' '+c.concept+' '+r.id+' '+r.title+' '+r.question+' '+text).toLowerCase(),text]
   }))
 }
 const terms=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=indexCache.filter(([r,t])=>terms.length?terms.every(w=>t.includes(w)):r.star);
 $('#results').innerHTML='<small>'+(terms.length?matches.length+' 个相关小节':'试试首轮 12 项')+'</small>'+matches.map(([r,,body])=>{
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
 let key=location.hash.slice(1)||'home',group='home';
 const match=/^(ch|quiz|code|work|mock|drill|lab|s)(\d+)(?:\.\d+\.\d+)?$/.exec(key);
 chapter=match?chapterBy(match[2]):null;
 if(chapter)group='ch'+chapter.n;
 else if(['first','routes','weeks','method','roles'].includes(key))group='routes';
 else if(['project','sample','solution','A','B','C'].includes(key))group='project';
 else if(['practice','interview'].includes(key))group='practice';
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
   $$('.part').forEach((el,i)=>{
    el.querySelectorAll('.item').forEach((row,j)=>{
     const c=catalog[i].chs[j];
     row.hidden=!(d.group==='all'||d.group===c.role||d.group==='star'&&first(c));
     if(!row.hidden)total++;
    });
    el.hidden=!el.querySelector('.item:not([hidden])');
   });
   $$('.filters button').forEach(t=>t.setAttribute('aria-pressed',String(t===b)));
   $('#tally').textContent=total+' 章';
 }else if(d.export){report(d.export)}
 else if(d.clear){delete state.due[d.clear];save();navigate()}
 else if(chapter){
   const c=chapter;
   if(d.opt!=null){state.answers[c.n+'-'+b.closest('.quiz').dataset.qi]=Number(d.opt);feedback(c)}
   else if(d.retry){c.quiz.forEach((_,i)=>delete state.answers[c.n+'-'+i]);feedback(c);focusSection('quiz'+c.n)}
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
 if(chapter&&e.key==='ArrowLeft'&&chapter.n>0)location.hash='ch'+(chapter.n-1);
 if(chapter&&e.key==='ArrowRight'&&chapter.n<28)location.hash='ch'+(chapter.n+1);
});
if('scrollRestoration' in history)history.scrollRestoration='manual';
window.addEventListener('hashchange',navigate);navigate();

'use strict';
const $=s=>document.querySelector(s), $$=s=>Array.from(document.querySelectorAll(s));
const foundation=guide.foundation;
const chapters=[foundation,...parts.flatMap(p=>p.chs)], rows=c=>c.units.flatMap(u=>u.rows), lessons=chapters.flatMap(rows);
const role={intro:'数学基础',R:'研究主线',M:'量化 ML',T:'选读 · 交易与做市',D:'选读 · 衍生品定价'};
const escapeHTML=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const storageKey='quantzh.reader.3', day=86400000;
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
standalone.quick='四笔机会 · 独立小交付';
standalone.screen='首次独立编程模拟';
for(let i=1;i<=10;i++)owners.set('math'+i,foundation);
const workshops=Object.values(guide.steps), sessions=new Map([['data',guide.steps.factors],['versions',guide.steps.panel]]);
const tasks=workshops.flatMap(w=>w.units);
for(const w of workshops){
 sessions.set(w.slug,w);
 for(const u of w.units){
   standalone[u.id]=w.title+' · '+u.title;
   sessions.set(u.id,w);
 }
}
// 早期记录没有内容版本。保留原勾选，只将改过题面或验收条件的旧读数单列。
const revised={
 '2.2':'时间条件与去重前后的行数','6.2':'延迟入场后的两腿净额','T2.5':'成交临界值与事件去重',
 basics2:'左连接的空白键',factors1:'列缩放与最小二乘',factors2:'近共线时的 HAC 方差',
 pair2:'回撤恰好触线与相差一分',train2:'机会完整性与同分排序',monitor2:'标签成熟与暂停阈值等号',
 panel2:'缺失发布时间或入库时间的财报',pair3:'逐期核对净值衔接',coding3:'极小误停概率的计算'
};
// 代码示例和选做题没有独立勾选，不能据此撤销原小节的阅读记录。
const related={
 versions:['迟到旧版对照（选做）','panel3'],
 codeR2:['扩展窗重训','2.4','R2'],codeR3:['排名中的重复与缺失','3.1','R3'],
 codeR5:['经验分位的取整','5.4','R5'],codeR7:['仓位上限恰好可行','7.4','R7'],
 codeR8:['回撤触线与零波动时的夏普','8.3','8.4','R8'],
 codeM1:['核对机会表，见过结果只算复现','M1.4','M1.5','M1'],
 codeM2:['监控批次完整性与暂停条件','M2.5','M2'],
 codeT1:['排队尾概率（选读）','T1.3','T1'],codeD1:['无套利边界（选读）','D1.2','D1'],
 quick:['四笔机会的完整快照与变费测试','quick'],screen:['封卷记录与新版独立测试','screen']
};
function oldChecks(s){
 const checks={};
 for(const id of Object.keys(revised))if(s.done[id])checks[id]=true;
 for(const [id,[, ...keys]] of Object.entries(related))
   if(keys.some(k=>s.done[k]||s.notes[k]))checks[id]=true;
 return checks;
}
const pending=id=>!!(revised[id]&&state.recheck[id]);
const currentRead=id=>!!state.done[id]&&!pending(id);
const taskProgress=()=>tasks.filter(u=>currentRead(u.id)).length+' / '+tasks.length+' 节实作已读';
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
const empty=()=>({done:{},pins:{},answers:{},notes:{},due:{},recheck:{},reviewRevision:2,last:'R1',dark:matchMedia('(prefers-color-scheme: dark)').matches});
const studyPages={A:'项目 A',B:'项目 B',C:'项目 C',interview:'项目答辩',board:'概率白板题'};
const canResume=key=>owners.has(key)||sessions.has(key)||Object.hasOwn(standalone,key)||Object.hasOwn(studyPages,key);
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
let state=empty(), offline='', timer, savedRaw=null;
try{
 savedRaw=localStorage.getItem(storageKey);
 const recent=savedRaw??localStorage.getItem('quantzh.reader.2');
 const raw=recent??localStorage.getItem('quantzh.reader.1');
 if(raw!==null){
   const data=JSON.parse(raw);
   const record=v=>v!==null&&typeof v==='object'&&!Array.isArray(v);
   if(!record(data)||['notes','done','pins','answers','due','recheck'].some(k=>k in data&&!record(data[k])))throw Error();
   state=recent===null?migrate(data):Object.assign(empty(),data);
   if(!Object.hasOwn(data,'recheck'))state.recheck=oldChecks(state);
   else if(!data.reviewRevision){
     // 只补本次改动，不恢复已核对过的其他项目。
     const checks=oldChecks(state);
     for(const id of ['panel2','pair3','train2','coding3','codeM2','codeR3'])if(checks[id])state.recheck[id]=true;
   }
   const start=moved.get(state.started)||state.started;
   state.started=typeof start==='string'&&start.startsWith('#')&&canResume(start.slice(1))?start:undefined;
   if(savedRaw===null)save();
 }
}catch{offline='无法读取原记录，已停止写入以免覆盖。'}
function message(s){$('#flash').textContent=s;$('#flash').classList.add('show');clearTimeout(timer);timer=setTimeout(()=>$('#flash').classList.remove('show'),2500)}
function save(){
 if(!offline)try{
   if(localStorage.getItem(storageKey)!==savedRaw){
     offline='其他页面已更改记录，本页暂停保存。请先导出本页，再刷新。';
   }else{
     const raw=JSON.stringify(state);
     localStorage.setItem(storageKey,raw);
     savedRaw=raw;
   }
 }catch{offline='浏览器无法保存记录，请在关闭页面前导出。'}
 if(offline)message(offline+' 请到「我的复习」导出。')
}
function theme(){document.documentElement.classList.toggle('dark',!!state.dark)}
theme();
$('#theme').onclick=()=>{state.dark=!state.dark;theme();save()};
const hours=id=>guide.durations[id];
const count=c=>rows(c).filter(r=>currentRead(r.id)).length;
const nDone=()=>lessons.filter(r=>currentRead(r.id)).length;
const byId=id=>lessons.find(s=>s.id===id);

function href(h,t,cl=''){return `<a href="${h}" class="${cl}">${t}</a>`}
function head(k,t,p=''){return `<p class="kicker">${k}</p><h1>${t}</h1>${p?`<p class="deck">${p}</p>`:''}`}
function download(f,b64,t){return `<a class="download" download="${f}" href="data:application/octet-stream;base64,${b64}">↓　${t}</a>`}
const sublinks=c=>c===foundation?'<div class="jump"><a href="#ch0">数学基础</a><a href="#drill0">10 道经典题</a></div>':`<div class="jump">${href('#quiz'+c.n,'章前诊断')}${href('#lab'+c.n,'数值实验')}${href('#code'+c.n,'代码实现')}${href('#work'+c.n,'工作交付')}${href('#drill'+c.n,'变式练习')}${href('#mock'+c.n,'模拟面试')}</div>`;
function listItem(c){
 const k=count(c);
 return `<a class="item" href="#ch${c.n}"><span class="ord">${c.num}</span><span><strong>${c.title}</strong><small>${c===foundation?"诊断免修 · ":["T","D"].includes(c.role)?"选读 · ":""}${c.concept}　·　约 ${hours(c.n)} h</small></span><em>${role[c.role]}</em><span class="stat">${k===rows(c).length?'✓':k?k+'/'+rows(c).length:'→'}</span></a>`
}
function rail(){
 const done=nDone();
 return `<aside class="toc"><div class="progress"><div class="flex"><b>章节已读</b><span>${done} / ${lessons.length}</span></div><progress max="${lessons.length}" value="${done}"></progress><small>${taskProgress()}</small></div><h4>主线与专题</h4>${parts.map(p=>href('#'+p.id,'<small>'+p.chs[0].num+'</small>'+p.title)).join('')}<hr>${href('#setup','环境与空白包')+href('#tasks','独立实作')+href('#ch0','第 0 章 · 数学基础')+href('#roles','按岗位查找重点')+href('#hours','全书用时')+href('#diagnosis','数学诊断')+href('#board','概率白板题')}</aside>`
}
function home(){
 const last=chapterBy(state.last), has=!!state.started;
 const key=state.started?.slice(1);
 const resume=sessions.get(key)?.title||standalone[key]||studyPages[key]||last?.num;
 const hero=`<div class="hero"><div>${head('QUANTITATIVE FINANCE　/　中文实战教材','量化研究，从一笔账开始','100 笔交易赢了 60 笔，为什么还亏钱？自己核对选股账本、训练模型，再算误停的代价。QR 与量化 ML 主线预计 79 小时，做市和期权选读。')}<div class="actions">${href(has?state.started:'#setup',has?'继续学习'+(resume?' · '+resume:'')+'　→':'环境与空白包　→','solid')+href('#map',courseMap.icon+'全书思维导图','outline open-map')+href('#fast','第一周 12 小时','outline')+href('#lunch','随机午读','outline')+href('#routes','全书用时与路线','outline')}</div></div>
 <a class="teaser" href="#sample"><div class="flex"><small>实战试做　/　45 分钟</small><span>↗</span></div><div class="tiles" aria-hidden="true">${Array.from({length:21},(_,i)=>{let row=Math.floor(i/7),col=i%7;return '<i class="'+(col===3?'mid':col>=row&&col<row+5?'yes':'')+'"></i>'}).join('')}</div><b>100 个五日窗口，<br>真有 100 份独立证据吗？</b><small>第 4 章　·　复核一份回测周报</small></a></div>`;
 const opts={all:'全部',intro:'数学基础',R:'研究主线',M:'量化 ML',T:'交易与做市',D:'定价'};
 const changes=Object.keys(state.recheck).length?href('#review','查看旧版记录与修订项 →','record'):'';
 return `<div class="shell">${rail()}<div class="body">${hero}${changes}<div class="flex heading"><h2>独立实作</h2>${href('#first','按顺序学习 →')}</div>${workshopLinks()}<div class="flex heading" id="index"><h2>章节目录</h2><span id="tally">8 章主线 · 5 章专题 · 数学基础</span></div>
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
 return `<label for="note">用本章结果写下判断</label><textarea id="note" rows="5" placeholder="我的建议、关键数字、哪条假设改变会让我改主意……"></textarea><div class="flex"><small>草稿保存在当前浏览器</small><button class="minor" data-export="${c.n}">导出本章记录 ↓</button></div>`
}
function pager(c){
 const track=chapters.filter(t=>t.role===c.role), i=track.indexOf(c);
 const end={intro:['#basics','Python 补习'],R:['#execution','执行成本'],M:['#C','项目 C'],T:['#B','项目 B'],D:['#board','白板题']};
 const next=({R2:['#panel','时间戳面板'],M1:['#train','逐折训练']})[c.n]||
   (track[i+1]?['#ch'+track[i+1].n,'下一章']:end[c.role]);
 return href(i?'#ch'+track[i-1].n:'#index',i?'← 上一章':'← 目录')+href('#ch'+c.n,'章首 ↑')+href(next[0],next[1]+' →','solid');
}
function drill(p,i,id=''){
 const onward={math1:['math3','选盒'],math3:['math7','复制样本'],math7:['math10','最小方差'],math10:['basics','Python 补习']}[id];
 return `<div class="drill" ${id?'id="'+id+'"':''}><h3>${i+1}　${p.title}</h3><div class="text">${p.q}<details><summary>给我提示</summary>${p.hint}</details><details><summary>展开解答</summary>${p.ans}</details>${onward?href('#'+onward[0],'诊断下一步 · '+onward[1]+' →'):''}</div></div>`
}
function reader(c){
 const n=c.n,base=byId(c.base);
 const projectLink=({R3:href('#A','在项目 A 检验选股信号 →'),R4:href('#sample','复核模拟周报 →'),R5:href('#audit','查验冻结配置 →'),R8:href('#audit','评审项目 A 的配对结果 →')})[n]||'';
 return `<div class="shell"><div class="navwrap"><button id="chapMenu" aria-expanded="false">本章目录 ＋</button>${chapterNav(c)}</div>
 <article class="body paper" id="ch${n}">${head('第 '+c.num+' 章　/　'+role[c.role]+(n==='0'?'　/　诊断约 ':'　/　约 ')+hours(c.n)+' 小时',c.title,c.concept)}
 ${n==='0'?`<div class="text">${href("#diagnosis","先用四道题决定免修范围 →")}${c.opening}</div><div class="jump">${c.units.map(u=>href('#s'+u.rows[0].id,u.title)).join('')}${href('#drill0','经典课后题 ↓')}</div>`:`<p class="aside">回看　${href('#s'+base.id,base.id+' '+base.title)}</p>
 <div class="opening">${c.q}</div><details><summary>解题思路</summary>${c.why}</details>
 ${quiz(c)}`}
 ${c.units.map((u,i)=>`<section class="unit">${u.title?`<h2><small>${u.id}</small>${u.title}</h2>`:''}${u.rows.map(r=>`<section id="s${r.id}" class="topic"><div class="flex"><a class="label" href="#s${r.id}" aria-label="小节链接 ${r.id}">${r.id}</a><button data-pin="${r.id}">收藏</button></div><h3>${r.question}</h3><div class="text">${r.body}</div><div class="finish"><button data-read="${r.id}">标记已读</button><a href="#ch${n}">章首 ↑</a></div></section>`).join('')}</section>`).join('')}
 ${n==='0'?'':`<section class="area" id="lab${n}">${labHTML(n)}</section>
 <section class="area" id="code${n}"><h2>动手实现</h2><p>${n==='M1'?href('#train','先完成逐折训练，再看基准结果。'):''}${c.out} 先写下预期与验算方法，再运行示例。</p><details><summary>核对参考实现与代码下载</summary><div class="flex"><small>Python 3.10+ · 标准库</small>${download(c.filename,c.script,'下载代码')}</div><div class="text">${c.code}</div></details></section>
 <section class="area" id="work${n}"><h2>工作交付</h2><div class="task"><small>验收要求</small><p>${c.out}</p></div>${note(c)}<details><summary>查看交付示范</summary><div class="text">${c.job}</div></details>${projectLink}</section>`}
 <section class="area" id="drill${n}"><h2>${n==='0'?'经典课后题':'变式练习'}</h2>${c.extra.map((p,i)=>drill(p,i,n==='0'?'math'+(i+1):'')).join('')}</section>
 ${n==='0'?'':`<section class="area" id="mock${n}"><h2>模拟面试</h2><p>${c.ask}</p><details><summary>查看追问解析与英文示范</summary><div class="text">${c.mock}</div></details></section>`}
 <section class="task schedule"><b>下次复习</b><p class="aside">在「我的复习」查看计划。</p><div class="filters">${[1,3,7,30].map(x=>`<button data-days="${x}">${x} 天后</button>`).join('')}</div><p id="when"></p></section>
 <div class="pager">${pager(c)}</div>
 </article></div>`
}
function progress(c){
 const text=count(c)+' / '+rows(c).length;
 $('.pg').innerHTML='<div class="flex"><small>本章已读</small><span>'+text+'</span></div><progress max="'+rows(c).length+'" value="'+count(c)+'"></progress>';
 markButtons();
 $('#when').textContent=state.due[c.n]?'下次计划　'+new Date(state.due[c.n]).toLocaleDateString('zh-CN'):'';
}
function markButtons(){
 for(const type of ['read','pin']){
   $$('[data-'+type+']').forEach(b=>{
     const id=b.dataset[type],yes=type==='read'?currentRead(id):!!state.pins[id];
     b.setAttribute('aria-pressed',String(yes));
     b.textContent=type==='read'?(pending(id)?'旧版已读 · 复测后确认':yes?'✓ 已读':'标记已读'):(yes?'★ 已收藏':'☆ 收藏');
   })
 }
}
function bindDraft(el,id){
 // 直接赋值，避免 HTML 解析器吞掉笔记的第一个换行。
 el.value=state.notes[id]||'';
 el.oninput=()=>{state.notes[id]=el.value;save()};
}
function setReader(c){
 feedback(c); progress(c);if(c!==foundation)mountLab(c.n);
 if($('#note'))bindDraft($('#note'),c.n);
 $('#choose').onchange=e=>{location.hash='ch'+e.target.value};
 $('#chapMenu').onclick=e=>{let v=$('.navwrap').classList.toggle('opened');e.target.setAttribute('aria-expanded',v);e.target.textContent=v?'收起目录 −':'本章目录 ＋'};
}
function enableCopy(){
 $$('pre').forEach(el=>{
   const b=document.createElement('button');b.className='copy';b.textContent='复制代码';
   b.onclick=async()=>{try{await navigator.clipboard.writeText(el.innerText);message('已复制')}catch{const range=document.createRange();range.selectNodeContents(el);getSelection().removeAllRanges();getSelection().addRange(range);message('已选中，请按复制键')}};
   el.before(b)
 })
}
function layout(title,body,sub='',id=''){
 return `<div class="shell">${rail()}<article class="body paper"${id?` id="${id}"`:''}>${head('QUANT　/　学习中心',title,sub)}${body}</article></div>`
}
function guidePage(id,title){
 return `<section class="area" id="${id}"><h2>${title}</h2><div class="text">${guide[id]}</div></section>`
}
function workshopLinks(){
 return `<div class="jump">${workshops.map(w=>href('#'+w.slug,w.title)).join('')}</div>`;
}
const blankPack=()=>download('quant-blank.zip',guide.packs.blank,'空白包 · 含快速任务与七组练习');
function workshop(w){
 const next={basics:['chR1','第 1 章'],panel:['chR3','第 3 章'],execution:['A','项目 A'],
   pair:['factors','月度归因'],factors:['chM1','M1'],train:['chM2','M2'],monitor:['board','概率白板'],coding:['interview','项目答辩']}[w.slug];
 const noteField=(id,text)=>`<label class="draft">${text}<textarea rows="3" data-draft="${id}"></textarea></label>`;
 const sections=w.units.map((u,i)=>`
   <section class="unit" id="${u.id}">
    <div class="flex"><a class="label" href="#${u.id}">${i+1} / 3　·　小节链接</a><button data-pin="${u.id}">收藏</button></div>
    <h2>${u.title}</h2><div class="text">${u.body}</div>
    ${noteField(u.id,['预测与理由','自己写的检查和失败用例','独立验算与口述结论'][i])}
    <div class="finish"><button data-read="${u.id}">标记已读</button>${href(i<2?'#'+w.units[i+1].id:'#'+w.slug,i<2?'下一节 →':'回到任务 ↑')}</div>
   </section>`).join('');
 return layout(w.title,`<p>必学 · ${hours(w.slug)} 小时${w.slug==='factors'?'，另有取数 0.5 小时':''}。先预测，再独立完成，最后核对。笔记保存在当前浏览器。</p>
   ${w.reference?blankPack():''}
   <div class="jump">${href('#setup','环境')+w.units.map((u,i)=>href('#'+u.id,(i+1)+'　'+u.title)).join('')+href('#tasks','全部实作')}</div>
   ${sections}${w.slug==='factors'?guidePage('data','获取真实月表与核对版本'):''}
   <details class="solution"><summary>独立验算后核对答案与口述思路</summary><div class="text">${w.solution}</div></details>
   ${w.reference?`<details class="reference"><summary>AI 生成参考实现与参考包</summary><p>解压到新目录，避免覆盖自己的作业。运行 <code>python practice/check_${w.slug}.py --reference</code> 核对。</p>${download('quant-reference.zip',guide.packs.reference,'参考包 · 含快速任务与七组实现')}<div class="text">${w.reference}</div></details>`:''}
   <div class="pager">${href('#review','查看笔记')+href('#'+next[0],next[1]+' →','solid')}</div>`,'',w.slug);
}
function earlierDraft(id){
 return state.recheck[id]?'<p class="aside">旧版草稿保留。请用新版检查器复核完整快照，旧自评只作历史记录。</p>':'';
}
function screenPage(){
 return layout(standalone.screen,`${blankPack()}
  <div class="text">${guide.screen}</div>
  ${earlierDraft('screen')}<label class="draft">本机记录 · 用时、失败用例、提示级别、四项分数
  <textarea rows="4" data-draft="screen" placeholder="日期 / 首测或复测 / 正确性、时间隔离、调试、解释各 0–2 分"></textarea></label>
  <div class="jump">${href('#fast','快速路线')+href('#quick','完成小交付')+href('#interview','项目答辩')}</div>`,
  '闭卷 40 分钟 · 计入四笔机会的 3 小时','screen');
}
function fastPage(){
 const q=guide.quick;
 return layout('第一周 · 12 小时快速路线',`
 <div class="jump">${href('#screen','40 分钟闭卷')+href('#quick','3 小时小交付')+href('#lunch','随机午读')+href('#hours','79 小时全路线')}</div>
 <div class="text">${guide.fast}</div>
 <section id="quick" class="area">
  <h2>四笔机会 · 3 小时独立交付</h2>
  <div class="text">${q.prompt}</div>
  ${earlierDraft('quick')}<label class="draft">预判、失败用例与独立验算（仅本机保存）<textarea rows="4" data-draft="quick"></textarea></label>
  ${blankPack()}<div class="text">${q.task}</div>
  <details class="solution"><summary>验算后核对账本和反例</summary><div class="text">${q.solution}</div></details>
  <details class="reference"><summary>AI 生成参考实现</summary><p>另解压到新目录，进入参考包根目录运行 <code>python practice/check_quick.py --reference</code>。不加参数会检查空白文件。</p>${download('quant-reference.zip',guide.packs.reference,'参考包')}<div class="text">${q.reference}</div></details>
  <div class="jump">${href('#fast','回到快速路线')+href('#first','继续完整主线')}</div>
 </section>
 <section class="area" id="lunch">
  <div class="flex"><h2>随机午读</h2><button type="button" class="minor" id="redraw">换一节</button></div>
  <p>先口算，再点标题看原例。按每分钟读 100 字估计，每节正文约 3–4 分钟。只在原文标记已读。</p>
  <div id="today" class="task text" aria-live="polite"></div>
  <h3>全部 12 节</h3><div class="text" id="lunchtime">${guide.lunch}</div>
 </section>`,'12 小时已计入主线。9 小时分段练习，3 小时独立交付。','fast');
}
function pickLunch(change=false){
 const choices=$$('#lunchtime li'), today=new Date().toDateString();
 const last=choices.find(el=>el.querySelector('a').hash===state.lunch?.hash);
 let item=last;
 if(change||!last||state.lunch.date!==today){
   const others=choices.filter(el=>el!==last);
   const unread=others.filter(el=>!currentRead(el.querySelector('a').hash.slice(2)));
   const pool=unread.length?unread:others;
   item=pool[Math.floor(Math.random()*pool.length)];
   state.lunch={date:today,hash:item.querySelector('a').hash};
   save();
 }
 $('#today').innerHTML=item.innerHTML;
}
function routePage(){
 return layout('全书用时与学习路线',`<div class="jump">${href('#fast','第一周 12 小时')+href('#lunch','随机午读')+href('#setup','环境与空白包')+href('#diagnosis','数学诊断')+href('#hours','全书用时')+href('#first','阅读顺序')+href('#method','项目用时与练法')+href('#roles','岗位重点')}</div>
 <div class="route-content"><section class="area" id="setup"><h2>环境与首次运行</h2>${blankPack()}<div class="text">${guide.setup}</div>${href('#diagnosis','接着做四道数学诊断 →')}</section>${guidePage('diagnosis','第 0 章 · 诊断与免修')+guidePage('hours','全书用时估算')+guidePage('first','主线学习顺序')+guidePage('method','逐章预算与练法')+guidePage('roles','按目标岗位调整顺序')}</div>`)
}
function projectPage(){
 return layout('实战项目',`<p class="deck">主线做 A 和 C。周报已计入第 4 章，C 的逐折训练另列 3 小时。做市 B 选读。${href("#method","查看项目用时明细 →")}</p>
 <div class="jump">${href('#sample','45 分钟试做')+href('#A','A · 选股')+href('#B','B · 做市选读')+href('#C','C · 模型可靠性')+href('#audit','评审清单')}</div>
 ${guidePage('sample','复核周报 · 第 4 章练习')}<details id="solution"><summary>核对评审意见与下载参考程序</summary><div class="text">${guide.solution}</div></details>${href('#s4.4','回第 4 章核对推导 →')}
 ${['A','B','C'].map((k,i)=>`<section class="area" id="${k}"><h2>${k}　${k==='B'?'选读 · ':''}${['复核一条选股信号','回放做市商的订单流','检验模型的可靠性'][i]}<small>约 ${hours(k)} h</small></h2><div class="text">${i===0?guide.project:guide[k]}</div>
 ${download(k+'.py',files[k+'.py'],'项目 '+k+' · 生成器与基准代码')}<details><summary>查看交付示范与模拟结果</summary><div class="text">${guide['result'+k]||''}</div></details>
 <div class="jump">${k==='A'?href('#audit','评审清单'):''}${href(['#pair','#chD1','#monitor'][i],['独立配对核账 →','选读 D1 · 期权复制 →','独立复核监控 →'][i])}</div></section>`).join('')}
 ${guidePage('audit','项目 A · 交付前自己审一遍')}`)
}
function practice(){
 return layout('练习与模拟面试',`<div class="jump">${href('#screen','独立编程模拟')+href('#sample','45 分钟试做')+href('#board','概率白板题')+href('#interview','项目深挖')+href('#review','查看错题')}</div>
 <section id="tasks"><h2>独立实作</h2>${workshopLinks()}${href('#setup','环境与空白包 →')}</section>
 ${chapters.map(c=>`<div class="exercise"><strong>${c.num}　${c.title}</strong><small>${c===foundation?'从回本涨幅到最小方差组合，复习五组基础概念。':c.ask}</small>${sublinks(c)}</div>`).join('')}
 <section class="area" id="board"><h2>概率白板题<small>约 ${hours("board")} h</small></h2>${guide.board.map((p,i)=>drill(p,i,'board'+(i+4))).join('')}${href('#coding','接着做现场编程 →')}</section>
 ${guidePage('interview','项目汇报与追问 · 约 '+hours('interview')+' 小时')}`,'准备笔试时练基础题、诊断和白板题。准备技术面时，从一段能运行的代码讲到一个能被反驳的结论。')
}
function review(){
 const entries=Object.entries(state.due).filter(([n])=>chapterBy(n)||Object.hasOwn(standalone,n)).sort((a,b)=>a[1]-b[1]);
 const wrong=chapters.flatMap(c=>c.quiz.flatMap((q,i)=>{const answer=state.answers[q.key];return answer!=null&&q.correct!==answer?[href('#quiz'+c.n,c.num+'　'+q.q,'record')]:[]}));
 const pins=lessons.filter(r=>state.pins[r.id]).map(r=>href('#s'+r.id,r.id+'　'+r.question,'record'));
 const notes=chapters.filter(c=>state.notes[c.n]).map(c=>href('#work'+c.n,c.num+'　'+c.title,'record'));
 for(const [id,label] of Object.entries(standalone)){
   if(state.pins[id])pins.push(`<div class="record flex">${href('#'+id,label)}<button data-unpin="${id}" class="minor">取消收藏</button></div>`);
   if(state.notes[id])notes.push(`<details><summary>${label} · ${sessions.has(id)||id==='quick'||id==='screen'?'实作记录':'旧版笔记'}</summary><p class="old-note">${escapeHTML(state.notes[id])}</p>${href('#'+id,'回到题目 →')}</details>`);
 }
 const block=(t,arr,emp)=>`<h2>${t} <small>${arr.length}</small></h2>${arr.join('')||'<p class="aside">'+emp+'</p>'}`;
 const retests=Object.keys(revised).filter(pending).map(id=>
   href((sessions.has(id)?'#':'#s')+id,id+'　'+revised[id],'record'));
 const extra=Object.keys(related).filter(id=>state.recheck[id]).map(id=>
   `<div class="record flex">${href('#'+id,related[id][0])}<button class="minor" data-checked="${id}">已核对</button></div>`);
 const planned=entries.map(([n,time])=>`<div class="flex record">${href(destination(n),(time<=Date.now()?'到期　':new Date(time).toLocaleDateString('zh-CN')+'　')+(chapterBy(n)?.title||standalone[n]))}<button class="minor" data-clear="${n}">完成复习</button></div>`);
 return layout('我的复习',`<div class="task"><b>${nDone()} / ${lessons.length} 个小节已读　·　${taskProgress()}　·　已答 ${Object.keys(state.answers).length} 题</b><progress max="${lessons.length}" value="${nDone()}"></progress>
 <p>${offline||'记录仅存于当前浏览器。网页、离线文件和其他设备不会自动同步。'} 导出的 Markdown 供异地查阅，不能自动恢复勾选。换设备前请分别导出并保留两份。</p><div class="actions">${href(state.started||'#setup','继续学习','solid')}<button class="outline" data-export="all">导出全部记录</button></div></div>
 ${retests.length?block('旧版已读 · 待复测',retests)+'<p class="aside">旧记录没有教材版本。修订题暂不计入本版已读。复测后在原小节末尾确认，已按新版核过的可直接确认。请另解压新版练习包，保留自己的代码。</p>':''}
 ${extra.length?`<details><summary>相关示例与验收更新 · 不影响原进度</summary>${extra.join('')}</details>`:''}
 ${block('复习计划',planned,'在每章末尾选择下一次复习间隔。')+block('错题',wrong,'暂时没有错题。进入章前诊断即可开始。')+block('收藏',pins,'点小节标题旁的星号保存。')+block('交付草稿',notes,'在工作交付区写下你的意见。')}`)
}
function report(id){
 let s='# Quant 求职实战 · 学习记录\n\n';
 const stamp=new Date().toISOString();
 if(id==='all')s+='导出时间　'+stamp+'\n\n续读位置　'+(state.started||'#setup')+'\n\n';
 for(const c of chapters){
   if(id!=='all'&&c.n!==id)continue;
   s+='## '+c.num+'　'+c.title+'\n\n'+(c===foundation?'':'验收要求　'+c.out+'\n\n');
   for(const r of rows(c))s+='- ['+(currentRead(r.id)?'x':' ')+'] '+(state.pins[r.id]?'★ ':'')+r.id+' '+r.question+(pending(r.id)?'　旧版已读 · 待复测 '+revised[r.id]:'')+'\n';
   s+='\n';
   c.quiz.forEach((q,i)=>{const a=state.answers[q.key];if(a!=null)s+='- '+q.q+'　我的回答　'+q.opts[a]+'　'+(a===q.correct?'✓':'✗ 正解　'+q.opts[q.correct])+'\n'});
   if(c!==foundation)s+='\n### 我的交付意见\n\n'+(state.notes[c.n]||'尚未填写')+'\n\n面试追问　'+c.ask+'\n\n';
   if(state.due[c.n])s+='下次复习　'+new Date(state.due[c.n]).toLocaleDateString('zh-CN')+'\n\n';
 }
 if(id==='all')for(const [key,title] of Object.entries(standalone)){
   if(state.notes[key]||state.pins[key]||state.due[key]||state.done[key]){
     s+='## '+title+'\n\n'+(pending(key)?'旧版已读 · 待复测 '+revised[key]+'　':state.done[key]?'已读　':'')+(state.pins[key]?'★ 收藏':'')+'\n\n'+(state.notes[key]||'')+'\n\n';
     if(state.due[key])s+='下次复习　'+new Date(state.due[key]).toLocaleDateString('zh-CN')+'\n\n';
   }
 }
 for(const [key,[label]] of Object.entries(related)){
   if(state.recheck[key]&&(id==='all'||key==='code'+id))s+='可核对　#'+key+'　'+label+'\n\n';
 }
 const url=URL.createObjectURL(new Blob([s],{type:'text/markdown;charset=utf-8'})),a=document.createElement('a');
 const suffix=id==='all'?'-'+stamp.replace(/[:.]/g,'-')+'-'+Math.random().toString(36).slice(2,8):'';
 a.href=url;a.download='Quant-'+id+suffix+'.md';a.click();setTimeout(()=>URL.revokeObjectURL(url),1500)
}
const search=$('#search'),input=$('#keywords');
let indexCache;
function showResults(){
 if(!indexCache){
   const div=document.createElement('div');
   function searchable(html){
     div.innerHTML=html;
     // 折叠区只索引标题，搜索结果不能提前显示答案。
     div.querySelectorAll('details').forEach(d=>d.replaceWith(d.querySelector('summary')?.textContent||''));
     return (div.textContent||'').replace(/\s+/g,' ');
   }
   // Use the same subject and short prompt as the mind map, without indexing solutions.
   const topics=new Map();
   function collect(node){
     if(node.children)node.children.forEach(collect);
     else if(node.note)topics.set(node.target,node.title+' '+node.note+' ');
   }
   collect(guide.map);
   indexCache=chapters.flatMap(c=>rows(c).map(r=>{
     const text=(topics.get('s'+r.id)||'')+searchable(r.body);
     return [r,(c.num+' 第'+c.n.replace(/^R/,'')+'章 '+role[c.role]+' '+c.title+' '+c.concept+' '+r.id+' '+r.title+' '+text).toLowerCase(),text]
   }))
   for(const u of tasks){
     const text=(topics.get(u.id)||'')+searchable(u.body);
     indexCache.push([{id:u.id,question:u.title},(standalone[u.id]+' '+text).toLowerCase(),text]);
   }
 }
 const terms=input.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
 const matches=indexCache.filter(([r,t])=>terms.length?terms.every(w=>t.includes(w)):core.some(c=>rows(c)[0]===r));
 $('#results').innerHTML='<small>'+(terms.length?matches.length+' 个相关小节':'研究主线 · 各章首节')+'</small>'+matches.map(([r,,body])=>{
   const k=Math.max(0,body.toLowerCase().indexOf(terms[0])-20);
   return href((sessions.has(r.id)?'#':'#s')+r.id,escapeHTML(r.id+'　'+r.question)+'<small>'+escapeHTML(body.slice(k,k+72))+'…</small>','record')
 }).join('');
}
function openSearch(){showResults();if(!search.open)search.showModal();input.focus();input.select()}
$('#find').onclick=openSearch;$('#close').onclick=()=>search.close();input.oninput=showResults;
input.onkeydown=e=>{if(e.key==='Enter'&&!e.isComposing&&e.keyCode!==229)$('#results a')?.click()};
let active='',chapter=null,closeMap=null;
function focusSection(key){
 const el=document.getElementById(key);
 if(el?.tagName==='DETAILS')el.open=true;
 if(el)el.scrollIntoView({block:'start'});else scrollTo(0,0);
}
function navigate(){
 if(moved.has(location.hash))history.replaceState(history.state,'',moved.get(location.hash));
 const key=location.hash.slice(1)||'home';
 let group='home';
 const ws=sessions.get(key);
 chapter=owners.get(key)||null;
 if(key==='map')group='map';
 else if(chapter)group='ch'+chapter.n;
 else if(ws)group='task-'+ws.slug;
 else if(key==='screen')group='screen';
 else if(['fast','quick','lunch'].includes(key))group='fast';
 else if(['setup','diagnosis','first','routes','hours','method','roles'].includes(key))group='routes';
 else if(['project','sample','solution','A','B','C','audit'].includes(key))group='project';
 else if(['practice','tasks','interview','board'].includes(key)||Object.hasOwn(standalone,key))group='practice';
 else if(key==='review')group='review';
 if(active!==group||group==='home'||group==='review'){
  if(closeMap){closeMap();closeMap=null}
  document.body.classList.toggle('mapping',group==='map');
  $('#main').innerHTML=group==='map'?courseMap.page():chapter?reader(chapter):ws?workshop(ws):({home,review,screen:screenPage,fast:fastPage,routes:routePage,project:projectPage,practice})[group]();
  if(group==='map')closeMap=courseMap.mount();
  if(chapter)setReader(chapter);
  if(group==='fast'){pickLunch();$('#redraw').onclick=()=>pickLunch(true)}
  if(ws||group==='fast'||group==='screen'){
    markButtons();
    $$('[data-draft]').forEach(el=>bindDraft(el,el.dataset.draft));
  }
  enableCopy();
  active=group;
 }
 if(chapter){
   state.last=chapter.n;
   $('.navwrap').classList.remove('opened');$('#chapMenu').textContent='本章目录 ＋';$('#chapMenu').setAttribute('aria-expanded','false');
   $$('.chapter-toc a').forEach(a=>a.classList.toggle('current',a.hash===location.hash));
 }
 if(canResume(key)){state.started=location.hash;save()}
 document.title=(chapter?chapter.title:$('#main h1').textContent)+' · Quant 求职实战';
 $$('nav a').forEach(a=>a.classList.toggle('current',a.hash==='#'+(chapter?'home':ws||group==='screen'?'practice':group==='fast'?'routes':group)));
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
 else if(d.checked){
   delete state.recheck[d.checked];save();
   const group=b.closest('details');
   b.closest('.record').remove();
   if(!group.querySelector('[data-checked]'))group.remove();
 }
 else if(d.read||d.pin){
   const id=d.pin||d.read,dict=d.pin?state.pins:state.done;
   if(d.read&&pending(id))delete state.recheck[id];
   else if(dict[id])delete dict[id];else dict[id]=true;
   if(chapter)progress(chapter);
   else{markButtons();$('.progress small').textContent=taskProgress()}
   save();
 }
 else if(chapter){
   const c=chapter;
   if(d.opt!=null){state.answers[c.quiz[b.closest('.quiz').dataset.qi].key]=Number(d.opt);feedback(c)}
   else if(d.retry){c.quiz.forEach(q=>delete state.answers[q.key]);feedback(c);focusSection('quiz'+c.n)}
   else if(d.days){state.due[c.n]=Date.now()+day*Number(d.days);progress(c);message('已安排复习')}
   else return;
   save();
 }
});
document.addEventListener('keydown',e=>{
 if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch();return}
 if(search.open||e.target.matches('textarea,input,button,select')||e.altKey||e.metaKey||e.ctrlKey)return;
 if(e.key==='/'){e.preventDefault();openSearch()}
 if(e.target.closest('.scrolltable,pre,math,[contenteditable]'))return;
 if(chapter&&e.key==='ArrowLeft')location.hash=$('.pager a:first-child').hash;
 if(chapter&&e.key==='ArrowRight')location.hash=$('.pager a:last-child').hash;
});
if('scrollRestoration' in history)history.scrollRestoration='manual';
window.addEventListener('hashchange',navigate);navigate();

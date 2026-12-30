// Links are reader hashes. Only the temporary camera and expanded paths live here.
const courseMap=(()=>{
 const svg=(d,w=18)=>`<svg aria-hidden="true" width="${w}" height="${w}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="${d}"/></svg>`;
 const icon=svg('M3 10h5v4H3zM15 3h6v4h-6zM15 17h6v4h-6zM8 12h2q2 0 2-2V7q0-2 3-2M9 12h1q2 0 2 2v3q0 2 3 2',23);
 const chevron=svg('m9 6 6 6-6 6',15), arrow=svg('M5 19 19 5M6 5h13v13',14);
 let snapshot;
 function page(){
  return `<section id="map" aria-labelledby="mapTitle">
   <div class="map-top">
    <div class="map-heading"><a class="map-back" aria-label="返回教材" href="#home">${svg('M20 12H4m7-7-7 7 7 7')}<span>返回教材</span></a>
     <h1 id="mapTitle">全书思维导图</h1><small>${chapters.length} 章　/　${lessons.length} 节正文　/　${tasks.length} 节实作</small>
    </div>
    <button id="mapReset" class="map-reset" title="只保留一级分支">${svg('M3 5l6 7-6 7M21 5l-6 7 6 7',16)}收起分支</button>
   </div>
   <div id="mapCanvas" role="group" aria-label="点击分支展开或收起，点击概念查看复习卡，方向键移动焦点">
    <div id="mapBoard"></div>
   </div>
   <div class="map-tools">
    <div class="map-hint"><span class="wide-tip">点概念看公式与算例　 ·　</span>${arrow}<span class="wide-tip">打开正文　 ·　 拖动平移，滚轮缩放</span><span class="touch-tip">点概念看算例<br>拖动或双指缩放</span><button id="mapUp" hidden>${svg('M20 12H4m7-7-7 7 7 7',16)}上一级</button></div>
    <div class="map-controls" role="group" aria-label="导图缩放">
     <button id="mapMinus" aria-label="缩小" title="缩小">${svg('M5 12h14')}</button>
     <button id="mapZoom" aria-label="还原为百分之百" title="还原为 100%">100%</button>
     <button id="mapPlus" aria-label="放大" title="放大">${svg('M5 12h14M12 5v14')}</button><i></i>
     <button id="mapFit" aria-label="适应屏幕" title="将已展开的内容放入屏幕">${svg('M3 9V4h6m6 0h6v5M3 15v5h6m6 0h6v-5M9 9h6v6H9z')}</button>
    </div>
   </div></section>`;
 }
 function mount(){
  const area=$('#mapCanvas'), board=$('#mapBoard');
  const clamp=(v,lo,hi)=>Math.max(lo,Math.min(hi,v));
  const open=new Set(snapshot?.open||['0']);
  let branch=snapshot?.branch||'0';
  let W=area.clientWidth,H=area.clientHeight;
  if(!snapshot&&W>=800&&H>=450){
   open.add('0.2');
   if(W>=1120&&H>=620)open.add('0.2.0');
  }
  let dx=0,dy=0,z=1,bw=0,bh=0,layout=new Map(),restoring=false,overview=0;
  let lastLink=null;
  // One connected card at a time. Closing it restores the original study area.
  let reading=snapshot?.reading||null;
  const cardKey='card';
  const pad=12;
  const paint=()=>{
   dx=clamp(dx,Math.min(48,W/3)-bw*z,W-Math.min(48,W/3));
   dy=clamp(dy,Math.min(48,H/3)-bh*z,H-Math.min(48,H/3));
   board.style.transform=`translate(${dx}px,${dy}px) scale(${z})`;
   $('#mapZoom').textContent=Math.round(z*100)+'%';
   $('#mapMinus').disabled=z<=minZoom();
   $('#mapPlus').disabled=z>=2.5;
   $('#mapUp').hidden=branch==='0'||!open.has(branch);
  };
  const fitScale=()=>Math.min((W-(W<600?24:84))/bw,(H-32)/bh,1.25);
  const minZoom=()=>Math.max(.005,Math.min(.16,fitScale()));
  function fit(max=1.25){
   overview=max;
   z=clamp(fitScale(),minZoom(),max);
   dx=(W-bw*z)/2;dy=(H-bh*z)/2;paint();
  }
  function zoom(next,x=W/2,y=H/2){
   overview=0;
   const old=z;
   z=clamp(next,minZoom(),2.5);
   dx=x-(x-dx)*z/old;dy=y-(y-dy)*z/old;paint();
  }
  // Use real nodes, not the empty corners of the bounding rectangle, as landmarks.
  function nearest(){
   let best,dist=Infinity;
   for(const b of layout.values()){
    const d=Math.hypot(dx+(b.x+b.w/2)*z-W/2,dy+b.y*z-H/2);
    if(d<dist){best=b;dist=d}
   }
   return best;
  }
  function settle(){
   for(const b of layout.values()){
    const x=dx+b.x*z,y=dy+(b.y-b.h/2)*z,w=b.w*z,h=b.h*z;
    if(Math.min(W,x+w)-Math.max(0,x)>=Math.min(w*.8,112,W/2)&&
       Math.min(H,y+h)-Math.max(0,y)>=Math.min(h*.85,36,H/2))return;
   }
   const b=nearest();
   dx=W/2-(b.x+b.w/2)*z;dy=H/2-b.y*z;paint();
  }
  function remember(key){
   const b=layout.get(key)||(reading&&cardInView()?layout.get(cardKey):nearest());
   return {W,H,dx,dy,z,overview,branch,open:[...open],reading,anchor:b.key,
     x:(dx+(b.x+b.w/2)*z)/W,y:(dy+b.y*z)/H};
  }
  function restore(view){
   if(!view){fit(1.08);return}
   ({dx,dy,z,overview}=view);
   if(view.W===W&&view.H===H){paint();return}
   if(overview){fit(overview);return}
   if(reading&&view.anchor===cardKey){frameCard();return}
   // Browser chrome, window resizing or rotation can change both the available space
   // and the wrapping of Chinese titles. Restore around the same node at the same scale.
   const b=layout.get(view.anchor);
   dx=W*view.x-(b.x+b.w/2)*z;
   dy=H*view.y-b.y*z;
   if(b.w*z<=W-2*pad)dx=clamp(dx,pad-b.x*z,W-pad-(b.x+b.w)*z);
   if(b.h*z<=H-2*pad)dy=clamp(dy,pad-(b.y-b.h/2)*z,H-pad-(b.y+b.h/2)*z);
   const group=layout.get(branch);
   if(group?.kids.includes(b)&&group.span*z<=H-2*pad){
    dy=clamp(dy,pad-(group.y-group.span/2)*z,H-pad-(group.y+group.span/2)*z);
   }
   paint();settle();
  }
  // Measure the actual Chinese text at the active font and viewport, before scaling.
  function draw(){
   layout=new Map();bw=0;
   const frag=document.createDocumentFragment(), paths=[];
   const gap=W<600?36:W<1000?62:86;
   function addCard(parent){
    const node=parent.node, c=guide.cards[node.target];
    const peers=parent.parent.node.children.filter(n=>guide.cards[n.target]);
    const i=peers.indexOf(node);
    const el=document.createElement('article');
    el.id='mapCard';el.className='map-node map-card';el.tabIndex=-1;
    el.dataset.path=cardKey;el.setAttribute('aria-labelledby','mapCardTitle');
    el.innerHTML=`
     <div class="card-top">
      <div id="mapCardTitle">${escapeHTML(node.title)}</div>
      <button data-action="close" aria-label="收起复习卡" title="收起复习卡 (Esc)">${svg('M6 6L18 18M18 6L6 18')}</button>
     </div>
     <div class="card-formula"><b>核心公式</b>${c.formula}</div>
     <div class="card-notes"><div class="card-text"><b>直观理解</b>${escapeHTML(c.intuition)}</div>
     <div class="card-text"><b>应用例子</b>${escapeHTML(c.example)}</div></div>
     <div class="card-foot">
      <button data-action="prev" aria-label="上一张" ${i?'':'disabled'}>${svg('M15 6L9 12L15 18')}</button>
      <span>${i+1} / ${peers.length}</span>
      <button data-action="next" aria-label="下一张" ${i+1<peers.length?'':'disabled'}>${svg('M9 6L15 12L9 18')}</button>
      <a href="#${node.target}">读原文 ${arrow}</a>
     </div>`;
    frag.append(el);
    const box={el,key:cardKey,level:parent.level+1,parent,kids:[]};
    layout.set(cardKey,box);
    return box;
   }
   function add(node,key,parent,level){
    const review=!!guide.cards[node.target], expandable=review||!!node.children;
    const el=document.createElement(expandable?'button':'a');
    el.className='map-node';el.dataset.path=key;el.dataset.depth=level;
    if(review){
     el.dataset.review=node.target;
     el.title=reading?.key===key?'收起复习卡':'展开公式、直觉与算例';
     el.setAttribute('aria-expanded',String(reading?.key===key));
     if(reading?.key===key)el.setAttribute('aria-controls','mapCard');
    }else if(node.children)el.setAttribute('aria-expanded',String(open.has(key)));
    else el.href='#'+node.target;
    const m=node.title.match(/^([MTD]?\d[\d.–]*) · (.+)$/);
    const text=m?`<span class="num">${m[1]}</span><span>${escapeHTML(m[2])}</span>`:escapeHTML(node.title);
    const caption=node.note?`<span class="map-topic"><span class="map-subject">${text}</span><span class="map-example">${escapeHTML(node.note)}</span></span>`:text;
    el.innerHTML=`<span class="map-copy">${level?'':icon}${caption}${expandable?'':arrow}</span>`+
        (expandable?`<span class="map-toggle" aria-hidden="true">${chevron}</span>`:'');
    frag.append(el);
    const box={el,key,node,level,parent,kids:[]};layout.set(key,box);
    if(review&&reading?.key===key)box.kids=[addCard(box)];
    else if(open.has(key))box.kids=node.children.map((c,i)=>add(c,key+'.'+i,box,level+1));
    return box;
   }
   const root=add(guide.map,'0',null,0);
   board.replaceChildren(frag);
   const formula=board.querySelector('.card-formula math');
   if(formula){
    const available=formula.parentElement.clientWidth;
    const natural=parseFloat(getComputedStyle(formula).width);
    if(natural>available)formula.style.fontSize=parseFloat(getComputedStyle(formula).fontSize)*(available-5)/natural+'px';
   }
   // Pack sibling subtrees against the occupied height in each column.
   // A long list at depth four need not force the first-level branches apart.
   const columns=[];
   function measure(b){
    b.w=b.el.offsetWidth;b.h=b.el.offsetHeight;
    columns[b.level]=Math.max(columns[b.level]||0,b.w);
    // Give long lists a smaller gutter so the first and last items fit together.
    const space=H<490?10:b.kids.length>8?10:b.level&&b.kids.length>=6?15:W<600?17:24;
    const bands=[];
    for(const child of b.kids){
     const sub=measure(child);
     child.shift=Math.max(0,...sub.map(([lo],i)=>bands[i]?bands[i][1]+space-lo:0));
     sub.forEach(([lo,hi],i)=>{
      bands[i]=[bands[i]?.[0]??lo+child.shift,hi+child.shift];
     });
    }
    const mid=(b.kids.at(-1)?.shift||0)/2;
    b.kids.forEach(c=>c.shift-=mid);
    b.span=b.kids.length?mid*2+Math.max(b.kids[0].h,b.kids.at(-1).h):b.h;
    return [[-b.h/2,b.h/2],...bands.map(([lo,hi])=>[lo-mid,hi-mid])];
   }
   const bands=measure(root), offset=-Math.min(...bands.map(r=>r[0]));
   bh=offset+Math.max(...bands.map(r=>r[1]));
   function place(b,x,y){
    b.x=x;b.y=y;bw=Math.max(bw,x+b.w);
    b.el.style.left=x+'px';b.el.style.top=b.y-b.h/2+'px';
    const a=x+b.w-2,lane=x+columns[b.level],end=lane+gap;
    const stroke=['#a6b1ff','#a1c9d9','#9cd4c3','#adcaef','#c5b4f5'][b.level]||'#add3cc';
    for(const kid of b.kids){
     place(kid,end,y+kid.shift);
     // A short label may have a much wider sibling. Turn only beyond the widest box.
     paths.push(`<path stroke="${stroke}" d="M${a} ${b.y} H${lane} C${lane+gap*.5} ${b.y},${end-gap*.5} ${kid.y},${end+1} ${kid.y}"/>`);
    }
   }
   place(root,0,offset);
   board.insertAdjacentHTML('afterbegin',`<svg id="mapLines" aria-hidden="true" width="${bw}" height="${bh}" fill="none" stroke-width="1.6" opacity=".92">${paths.join('')}</svg>`);
  }
  function reveal(b,kids=false,active=b){
   const right=Math.max(b.x+b.w,...(kids?b.kids:[]).map(c=>c.x+c.w));
   const half=kids?b.span/2:b.h/2;
   if((right-b.x)*z>W-2*pad){
    dx=kids&&b.kids.length?W-pad-right*z:pad-b.x*z;
   }else dx=clamp(dx,pad-b.x*z,W-pad-right*z);
   if(half*2*z>H-2*pad){
    // Start long lists at the top, keeping the active control reachable on short screens.
    if(kids&&b===active)dy=pad-(b.y-half)*z;
    dy=clamp(dy,pad-(active.y-active.h/2)*z,H-pad-(active.y+active.h/2)*z);
   }
   else dy=clamp(dy,pad-(b.y-half)*z,H-pad-(b.y+half)*z);
   paint();
  }
  function focus(box){
   restoring=true;box.el.focus({preventScroll:true});restoring=false;
  }
  function cardInView(){
   const b=layout.get(cardKey);
   return b&&dx+(b.x+b.w)*z>0&&dx+b.x*z<W&&dy+(b.y+b.h/2)*z>0&&dy+(b.y-b.h/2)*z<H;
  }
  function frameCard(control){
   const b=layout.get(cardKey),p=b.parent;
   overview=0;
   z=Math.min(1.08,(W-2*pad)/b.w,(H-2*pad)/b.h);
   // Keep the concept in view when there is room. Give small screens to the card.
   const left=(b.x+b.w-p.x)*z<=W-2*pad?p.x:b.x;
   dx=(W-(left+b.x+b.w)*z)/2;
   dy=H/2-b.y*z;
   // On successive cards keep the paging button under the same finger when possible.
   if(control){
    const btn=b.el.querySelector('[data-action="'+control.action+'"]');
    const x=control.x-(b.x+btn.offsetLeft+btn.offsetWidth/2)*z;
    const y=control.y-(b.y-b.h/2+btn.offsetTop+btn.offsetHeight/2)*z;
    dx=clamp(x,pad-b.x*z,W-pad-(b.x+b.w)*z);
    dy=clamp(y,pad-(b.y-b.h/2)*z,H-pad-(b.y+b.h/2)*z);
   }
   paint();
  }
  function showCard(key,control){
   const b=layout.get(key);
   if(reading?.key===key){closeCard();return}
   const sameGroup=reading&&layout.get(reading.key).parent===b.parent;
   const origin=sameGroup?reading.origin:reading?null:remember(key);
   reading={key,origin};
   branch=b.parent.key;
   draw();frameCard(control);focus(layout.get(cardKey));
  }
  function closeCard(){
   const {key,origin}=reading;
   reading=null;draw();
   const b=layout.get(key);
   if(origin)restore(origin);
   else z=1;
   // Leave a manually panned view alone unless paging moved to an off-screen concept.
   if(!origin||dx+b.x*z<0||dx+(b.x+b.w)*z>W||dy+(b.y-b.h/2)*z<0||dy+(b.y+b.h/2)*z>H)
    reveal(b.parent,true,b);
   focus(b);
  }
  function turnCard(step){
   const current=layout.get(reading.key);
   const peers=current.parent.kids.filter(b=>b.el.dataset.review);
   const peer=peers[peers.indexOf(current)+step];
   if(!peer)return;
   const action=step>0?'next':'prev';
   const r=board.querySelector('[data-action="'+action+'"]').getBoundingClientRect();
   const a=area.getBoundingClientRect();
   showCard(peer.key,{action,x:r.left+r.width/2-a.left,y:r.top+r.height/2-a.top});
  }
  function toggle(key){
   const old=layout.get(key);
   if(old.el.dataset.review){showCard(key);return}
   reading=null;
   overview=0;
   if(open.has(key)){
    for(const path of open)if(path===key||path.startsWith(key+'.'))open.delete(path);
   }else open.add(key);
   draw();
   const next=layout.get(key);
   branch=open.has(key)?key:next.parent?.key||'0';
   const show=layout.get(branch);
   dy+=(old.y-next.y)*z;
   if(key==='0'||(branch==='0'&&open.size===1))fit(1.08);
   else if(bw*z<=W-24&&bh*z<=H-24){
    dx=(W-bw*z)/2;dy=(H-bh*z)/2;paint();
   }else{
    // Leave the parent's chevron and all immediate child controls in reach on phones.
    const end=Math.max(...show.kids.map(c=>c.x+c.w));
    const limit=(W-24)/(end-(show.x+show.w-25));
    const vertical=Math.max(.8,(H-2*pad)/show.span);
    zoom(Math.min(Math.max(.88,z),limit,vertical),dx+next.x*z,dy+next.y*z);
    if(bw*z<=W-2*pad)dx=(W-bw*z)/2;
    if(bh*z<=H-2*pad)dy=(H-bh*z)/2;
    reveal(show,true,next);
   }
   if(!matchMedia('(prefers-reduced-motion: reduce)').matches)
    for(const child of next.kids)child.el.animate([{opacity:.15,transform:'translateX(-7px)'},{opacity:1,transform:'translateX(0)'}],{duration:160,easing:'ease-out'});
   focus(next);
  }
  board.addEventListener('focusin',e=>{
   if(!restoring&&e.target.matches(':focus-visible'))reveal(layout.get(e.target.closest('.map-node').dataset.path));
  });
  board.onkeydown=e=>{
   const b=layout.get(e.target.closest('.map-node')?.dataset.path);
   if(!b||e.altKey||e.ctrlKey||e.metaKey)return;
   if(reading&&e.key==='Escape'){e.preventDefault();closeCard();return}
   if(b.key===cardKey){
    if(e.key==='ArrowLeft'||e.key==='ArrowRight'){
     e.preventDefault();turnCard(e.key==='ArrowLeft'?-1:1);
    }
    return;
   }
   const all=[...layout.values()], i=all.indexOf(b);
   let to;
   switch(e.key){
    case 'ArrowRight':
     if(!b.kids.length&&b.el.tagName==='BUTTON'){e.preventDefault();toggle(b.key);return}
     to=b.kids[0];break;
    case 'ArrowLeft':
     if(b.kids.length){e.preventDefault();toggle(b.key);return}
     to=b.parent;break;
    case 'ArrowDown':to=all[i+1];break;
    case 'ArrowUp':to=all[i-1];break;
    case 'Home':to=all[0];break;
    case 'End':to=all.at(-1);break;
    default:return;
   }
   e.preventDefault();if(to){reveal(to);focus(to)}
  };
  $('#mapReset').onclick=()=>{reading=null;open.clear();open.add('0');branch='0';draw();fit(1.08)};
  $('#mapUp').onclick=()=>{if(reading)closeCard();else if(branch!=='0')toggle(branch)};
  $('#mapFit').onclick=()=>fit();
  function buttonZoom(next){
   const anchor=nearest();
   zoom(next);
   // The screen centre can fall on a connector. Retain a readable label when zooming in.
   if(anchor.w*z<=W-2*pad&&anchor.h*z<=H-2*pad)reveal(anchor);
   else settle();
  }
  $('#mapPlus').onclick=()=>buttonZoom(z*1.22);
  $('#mapMinus').onclick=()=>buttonZoom(z/1.22);
  $('#mapZoom').onclick=()=>buttonZoom(1);
  const pointers=new Map();
  let moved=false,gesture;
  function point(e){
   const r=area.getBoundingClientRect();return {x:e.clientX-r.left,y:e.clientY-r.top};
  }
  function readGesture(){
   const [a,b]=pointers.values();
   if(!b)return a;
   return {x:(a.x+b.x)/2,y:(a.y+b.y)/2,d:Math.max(1,Math.hypot(b.x-a.x,b.y-a.y))};
  }
  function start(){
   gesture={...readGesture(),z,dx,dy};
  }
  area.onpointerdown=e=>{
   if(e.button!==0)return;
   if(!pointers.size)moved=false;else moved=true;
   (e.target.closest('button,a,.map-node')||area).setPointerCapture(e.pointerId);
   pointers.set(e.pointerId,point(e));start();
  };
  area.onpointermove=e=>{
   if(!pointers.has(e.pointerId))return;
   pointers.set(e.pointerId,point(e));
   const now=readGesture();
   if(!moved&&Math.hypot(now.x-gesture.x,now.y-gesture.y)<5)return;
   moved=true;overview=0;area.classList.add('drag');
   z=gesture.d?clamp(gesture.z*now.d/gesture.d,minZoom(),2.5):gesture.z;
   dx=now.x-(gesture.x-gesture.dx)*z/gesture.z;
   dy=now.y-(gesture.y-gesture.dy)*z/gesture.z;
   paint();
  };
  area.onpointerup=area.onpointercancel=area.onlostpointercapture=e=>{
   if(!pointers.delete(e.pointerId))return;
   if(pointers.size)start();
   else{
    area.classList.remove('drag');
    if(moved)settle();
   }
  };
  area.addEventListener('click',e=>{
   if(moved&&e.detail){e.preventDefault();e.stopPropagation();return}
   const action=e.target.closest('[data-action]')?.dataset.action;
   if(action){
    if(action==='close')closeCard();
    else turnCard(action==='prev'?-1:1);
    return;
   }
   if(!e.ctrlKey&&!e.metaKey&&!e.shiftKey){
    lastLink=e.target.closest('a')?.closest('.map-node')?.dataset.path;
    if(lastLink&&lastLink!==cardKey)branch=layout.get(lastLink).parent.key;
   }
   const button=e.target.closest('button.map-node');
   if(button)toggle(button.dataset.path);
  },true);
  area.addEventListener('wheel',e=>{
   e.preventDefault();
   const {x,y}=point(e),delta=e.deltaY*(e.deltaMode===1?16:1);
   zoom(z*Math.exp(-clamp(delta*(e.ctrlKey ? .008 : .002),-.45,.45)),x,y);
   settle();
  },{passive:false});
  area.ondragstart=e=>e.preventDefault();
  draw();
  restore(snapshot);
  const resize=new ResizeObserver(()=>{
   if(!area.clientWidth||!area.clientHeight||W===area.clientWidth&&H===area.clientHeight)return;
   const key=document.activeElement?.dataset?.path;
   const view=remember();
   pointers.clear();area.classList.remove('drag');
   W=area.clientWidth;H=area.clientHeight;
   draw();restore(view);
   if(layout.has(key))focus(layout.get(key));
  });
  resize.observe(area);
  return ()=>{snapshot=remember(lastLink);resize.disconnect()};
 }
 return {page,mount,icon};
})();

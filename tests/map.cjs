// 离线运行 node tests/map.cjs，加 --live 验收 GitHub Pages。仅在隔离的临时浏览器里写测试记录。
const { chromium } = require('playwright');
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const live = process.argv.includes('--live');
const url = live ? 'https://alan200107.github.io/quantitative-finance-done-right_zh/' :
  pathToFileURL(path.resolve(__dirname, '../index.html')).href;

async function check(page, width) {
  const errors = [];
  page.on('pageerror', e => errors.push(e.message));
  page.setDefaultTimeout(5000);
  const at = id => page.locator('[id="' + id + '"]');
  const node = key => page.locator('#map .map-node[data-path="' + key + '"]');
  const hit = el => width < 700 ? el.tap() : el.click();
  const visible = el => el.evaluate(e=>{
    const a=e.getBoundingClientRect(), c=document.getElementById('mapCanvas').getBoundingClientRect();
    return a.left>=c.left-1 && a.right<=c.right+1 && a.top>=c.top-1 && a.bottom<=c.bottom+1;
  });
  const notBlank = async () => {
    assert(await page.locator('.map-node').evaluateAll(nodes=>{
      const c=document.getElementById('mapCanvas').getBoundingClientRect();
      return nodes.some(n=>{
        const a=n.getBoundingClientRect();
        return Math.min(a.right,c.right)-Math.max(a.left,c.left)>60 &&
               Math.min(a.bottom,c.bottom)-Math.max(a.top,c.top)>20;
      });
    }),'拖动结束后画布不应留白');
  };
  const reset = async () => {
    await hit(at('mapReset'));
    await page.waitForFunction(() => document.querySelectorAll('#map .map-node').length === 8);
    assert.equal(await node('0').getAttribute('aria-expanded'), 'true');
  };
  const response=await page.goto(url,{timeout:25000});
  if(live) {
    assert.equal(response.status(),200);
    assert((await response.body()).equals(require('node:fs').readFileSync(path.resolve(__dirname,'../index.html'))),
           '已发布的页面与当前构建结果不符');
  }
  await hit(page.locator('.hero a[href="#map"]'));
  await at('mapCanvas').waitFor();
  const { root, topics, units, cards } = await page.evaluate(() => ({
    root: guide.map, cards:guide.cards, topics: lessons.map(r => 's' + r.id), units: tasks.map(u => u.id)
  }));
  assert.equal(root.children.length, 7);
  assert.equal(topics.length, 75);
  assert.equal(units.length, 24);
  assert.deepEqual(Object.keys(cards).sort(),[...topics,...units].sort());
  const branches = [], leaves = [];
  const entries = new Map();
  function visit(item, key) {
    assert.ok(item.title.trim(), key);
    if (item.children) {
      assert.ok(item.children.length && !item.target, key);
      branches.push(key);
      item.children.forEach((child,i) => visit(child, key + '.' + i));
    } else {
      assert.ok(item.target && !item.target.startsWith('#'), key);
      assert(!entries.has(item.target), '重复入口 #' + item.target);
      entries.set(item.target, item);
      leaves.push([key, item.target]);
    }
  }
  visit(root, '0');
  const targets = new Set(leaves.map(([,id]) => id));
  assert.equal(targets.size, 234);
  for (const id of [...topics, ...units]) {
    assert.ok(entries.get(id)?.note?.trim(), '缺少应用提示 #' + id);
    assert.match(cards[id].formula,/<math display="block"/,id);
    assert.ok(cards[id].intuition.trim(),id);
    assert.match(cards[id].example,/\d/,id);
    if (topics.includes(id)) assert.ok(entries.get(id).title.startsWith(id.slice(1)+' · '), id);
  }
  // 先锁定候选，再打开单次切分的案例。月度归因与模拟账本各保留独立入口。
  function ordered(...ids) {
    const indices=ids.map(id=>leaves.findIndex(([,target])=>target===id));
    assert(indices.every((n,i)=>n>=0 && (!i || n>indices[i-1])), ids.join(' → '));
  }
  ordered('s4.3','sample','s4.4');
  ordered('sM1.3','train','train1','train2','train3','sM1.4','sM2.5','C','monitor');
  ordered('A','pair','audit','factors','data');
  assert.match(entries.get('sM1.4').note, /固定四叶树/);
  assert.match(entries.get('train2').title, /逻辑回归.*分类树/);

  await reset();
  await hit(at('mapFit'));
  const zoom = () => at('mapZoom').evaluate(el => parseFloat(el.textContent));
  const z = await zoom();
  assert.ok(z > 0);
  await hit(at('mapPlus'));
  const larger = await zoom();
  assert.ok(larger > z, '放大后百分比应增加');
  await hit(at('mapMinus'));
  assert.ok(await zoom() < larger, '缩小后百分比应减少');
  await hit(at('mapFit'));
  assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth + 1));
  if(width===1360){
    await page.mouse.move(300,700);
    await page.mouse.down();
    await page.mouse.move(1270,95,{steps:10});
    await page.mouse.up();
    await notBlank();
    const before=await zoom();
    await page.mouse.wheel(0,-180);
    await page.waitForFunction(n=>parseInt(document.querySelector('#mapZoom').textContent)>n,before);
    await reset();
  }
  if (width===390) {
    const cdp = await page.context().newCDPSession(page);
    const send = (type,touchPoints) => cdp.send('Input.dispatchTouchEvent',{type,touchPoints});
    const initial = await zoom();
    await send('touchStart',[{x:135,y:385,id:1},{x:245,y:385,id:2}]);
    await send('touchMove',[{x:95,y:345,id:1},{x:285,y:425,id:2}]);
    await send('touchEnd',[]);
    await page.waitForFunction(n=>parseInt(document.querySelector('#mapZoom').textContent)>n,initial);
    await reset();
    const before = await node('0.2').boundingBox(), x=before.x+20, y=before.y+20;
    await send('touchStart',[{x,y,id:1}]);
    await send('touchMove',[{x:x-70,y:y+55,id:1}]);
    await send('touchEnd',[]);
    const after = await node('0.2').boundingBox();
    assert(Math.abs(after.x-before.x+70)<2 && Math.abs(after.y-before.y-55)<2);
    assert.equal(await node('0.2').getAttribute('aria-expanded'),'false','拖动不应展开节点');
    await reset();
    await send('touchStart',[{x:20,y:740,id:1}]);
    await send('touchMove',[{x:325,y:64,id:1}]);
    await send('touchEnd',[]);
    await notBlank();
    await cdp.detach();
    await reset();
  }
  await hit(node('0.0'));
  assert(await visible(node('0.0.0')),'长分支从第一项开始');
  if(width!==320)assert(await visible(node('0.0.10')),'最后一项也应在可用高度内');
  await hit(node('0.0'));

  // 不写死标题、层数或布局坐标，按实际树路径打开第 2.3 节。
  const [leaf] = leaves.find(([,id]) => id === 's2.3');
  const chain = branches.filter(key => leaf.startsWith(key + '.') && key !== '0');
  const first = node(chain[0]);
  await hit(first.locator('.map-toggle'));
  assert.equal(await first.getAttribute('aria-expanded'), 'true');
  await first.press('Space');
  assert.equal(await first.getAttribute('aria-expanded'), 'false');
  assert.equal(await node(leaf).isVisible(), false);
  for (const key of chain) {
    const arrow = await node(key).locator('.map-toggle').boundingBox();
    assert.ok(arrow.x>=0 && arrow.x+arrow.width<=width+1,'箭头不可见 '+key);
    if (await node(key).getAttribute('aria-expanded') !== 'true') await hit(node(key).locator('.map-toggle'));
    assert.equal(await node(key).getAttribute('aria-expanded'), 'true', key);
  }
  const original = page.viewportSize(), level = await zoom();
  const resize = async (w,h) => {
    await page.setViewportSize({width:w,height:h});
    await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))));
    assert.equal(await zoom(),level,'改变视口后应保留缩放比例');
    assert(await visible(node(leaf)),'第 2.3 节应留在视口内');
  };
  if(width===390)await resize(844,390);
  await resize(width,original.height-44);
  const card=at('mapCard'), origin=await at('mapBoard').getAttribute('style');
  const expectCard=async id=>{
    assert.equal(new URL(page.url()).hash,'#map');
    assert.equal(await card.count(),1);
    assert(await visible(card),'卡片应在可用视口内 '+id);
    assert.equal(await card.locator('a').getAttribute('href'),'#'+id);
    assert.equal(await card.locator('math').count(),1);
    assert((await card.textContent()).includes(cards[id].example));
  };
  await hit(node(leaf));
  await expectCard('s2.3');
  await hit(card.locator('[data-action=next]'));
  await expectCard('s2.4');
  await hit(card.locator('[data-action=prev]'));
  await expectCard('s2.3');
  await card.press('ArrowLeft');
  await expectCard('s2.2');
  await card.press('ArrowRight');
  await card.press('Escape');
  assert.equal(await card.count(),0);
  assert.equal(await at('mapBoard').getAttribute('style'),origin);
  await hit(node(leaf));
  if(width===390){
    await page.setViewportSize({width:844,height:390});
    await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
    await expectCard('s2.3');
    await page.setViewportSize({width,height:original.height-44});
    await page.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
  }
  await expectCard('s2.3');
  await hit(card.locator('a'));
  await page.waitForURL('**#s2.3');
  await page.waitForFunction(()=>{
    const rect=document.getElementById('s2.3')?.getBoundingClientRect();
    return rect && rect.top>=document.querySelector('.bar').getBoundingClientRect().bottom && rect.top<innerHeight-50;
  });
  await hit(at('s2.3').locator('[data-read]'));
  await hit(at('s2.3').locator('[data-pin]'));
  await page.locator('#note').fill('离线导图核验 ' + width);
  await page.setViewportSize(original);
  await page.goBack();
  await at('mapCanvas').waitFor();
  await expectCard('s2.3');
  await hit(width<700?at('mapUp'):card.locator('[data-action=close]'));
  assert.equal(await zoom(),level,'读正文时改变高度，返回后不应缩到全图');
  assert(await visible(node(leaf)));
  assert.equal(await node(leaf).count(),1,'回到导图时保留原分支');
  if(width<700){
    await hit(at('mapUp'));
    assert.equal(await node(leaf).count(),0);
  }
  await reset();
  await page.reload();
  await at('mapCanvas').waitFor();
  await page.goto(url + '#s2.3');
  assert.equal(await page.locator('#note').inputValue(), '离线导图核验 ' + width);
  for (const attr of ['read','pin'])
    assert.equal(await at('s2.3').locator('[data-' + attr + ']').getAttribute('aria-pressed'), 'true');

  if (width === 1360 || width===390) {
    await page.goto(url + '#map');
    await reset();
    // 各层的坐标随展开而变，逐支触发 DOM 点击并核对实际生成的子节点。
    for (const key of branches) {
      const button = node(key);
      assert.equal(await button.evaluate(el => el.tagName), 'BUTTON', key);
      if (await button.getAttribute('aria-expanded') === 'false') await button.evaluate(el => el.click());
      await node(key + '.0').waitFor({state:'attached'});
      for (const [child,id] of leaves.filter(([k]) => k.slice(0,k.lastIndexOf('.')) === key)){
        if(cards[id])assert.equal(await node(child).getAttribute('data-review'),id);
        else assert.equal(await node(child).getAttribute('href'),'#'+id,child);
      }
    }
    const count = leaves.length + branches.length;
    const captions = await page.locator('.map-node[href],.map-node[data-review]').evaluateAll(nodes => nodes.map(e => [
      e.dataset.review||e.hash.slice(1), e.querySelector('.map-example')?.textContent || ''
    ]));
    assert.equal(captions.length,targets.size);
    for (const [id, note] of captions) assert.equal(note, entries.get(id).note || '', id);
    assert.equal(await page.locator('#mapLines path').count(), count-1);
    const overlaps=await page.locator('.map-node').evaluateAll(nodes=>{
      const boxes=nodes.map(n=>({x:n.offsetLeft,y:n.offsetTop,w:n.offsetWidth,h:n.offsetHeight}));
      return boxes.some((a,i)=>boxes.slice(i+1).some(b=>
        a.x<b.x+b.w && b.x<a.x+a.w && a.y<b.y+b.h && b.y<a.y+a.h));
    });
    assert.equal(overlaps,false,'展开全部分支后不能相互覆盖');
    const crossings=await page.evaluate(()=>{
      const boxes=Array.from(document.querySelectorAll('.map-node'),n=>
        [n.offsetLeft,n.offsetTop,n.offsetWidth,n.offsetHeight,n.dataset.path]);
      const crossed=[];
      for(const path of document.querySelectorAll('#mapLines path')){
        const len=path.getTotalLength();
        for(let d=4;d<len-4;d+=5){
          const q=path.getPointAtLength(d);
          const hit=boxes.find(([x,y,w,h])=>q.x>x+3 && q.x<x+w-3 && q.y>y+2 && q.y<y+h-2);
          if(hit){crossed.push(hit[4]);break}
        }
      }
      return crossed;
    });
    assert.deepEqual(crossings,[],'连线应避开其他节点');
    // Open each review with all surrounding branches expanded. Verify actual typeset bounds.
    const reviews=await page.evaluate(()=>{
      const byId=id=>document.querySelector('[data-review="'+id+'"]');
      const frame=document.getElementById('mapCanvas').getBoundingClientRect();
      const issues=[];
      for(const [id,c] of Object.entries(guide.cards)){
        byId(id).click();
        const el=document.getElementById('mapCard'), r=el.getBoundingClientRect();
        const formula=el.querySelector('math').getBoundingClientRect();
        const inset=el.querySelector('.card-formula').getBoundingClientRect();
        if(location.hash!=='#map'||el.querySelector('a').hash!=='#'+id||
           !el.innerText.includes(c.intuition)||!el.innerText.includes(c.example))
          issues.push([id,'content']);
        if(r.left<frame.left-1||r.right>frame.right+1||r.top<frame.top-1||r.bottom>frame.bottom+1||
           formula.left<inset.left||formula.right>inset.right||el.scrollWidth>el.clientWidth+1)
          issues.push([id,'clipping']);
        for(const other of document.querySelectorAll('.map-node:not(#mapCard)')){
          const a=other.getBoundingClientRect();
          if(a.left<r.right&&a.right>r.left&&a.top<r.bottom&&a.bottom>r.top)
            issues.push([id,'overlap',other.dataset.path]);
        }
      }
      return issues;
    });
    assert.deepEqual(reviews,[],'99 张复习卡的内容、公式与布局');
    await reset();
    const routes = {home:'量化研究', routes:'全书用时', project:'实战项目', practice:'练习与模拟面试', review:'我的复习'};
    for (const id of targets) {
      await page.goto(url + '#' + id);
      if (Object.hasOwn(routes,id)) {
        await page.locator('main h1').filter({hasText:routes[id]}).waitFor();
      } else {
        await at(id).waitFor();
      }
      assert.equal(new URL(page.url()).hash, '#' + id);
    }
    console.log('已验证全部叶子', leaves.length, '个，实际路由', targets.size, '个，含 75 节正文与 24 节实作');
  }
  assert.deepEqual(errors, []);
  console.log(width, '导图展开、键盘、缩放、复位与阅读记录回跳通过');
}

(async () => {
  const browser = await chromium.launch({headless:true, executablePath:process.env.CHROME_PATH || undefined,
    args:['--disable-background-networking']});
  try {
    for (const width of [1360,390,320]) {
      const context = await browser.newContext({viewport:{width,height:width===1360?950:846},
        offline:!live, isMobile:width<700, hasTouch:width<700});
      try { await check(await context.newPage(), width); }
      finally { await context.close(); }
    }
  } finally { await browser.close(); }
})().catch(e => { console.error(e); process.exitCode=1; });

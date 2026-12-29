// 安装 Playwright 后执行 node tests/browser.cjs，CHROME_PATH 可指定本机 Chrome。
const { chromium } = require("playwright");
const assert = require("node:assert/strict");
const path = require("node:path");
const fs = require("node:fs");
const {pathToFileURL} = require("node:url");
const url=pathToFileURL(path.resolve(__dirname,'../index.html')).href;
async function regression() {
  const browser=await chromium.launch({headless:true,executablePath:process.env.CHROME_PATH||undefined,args:['--disable-background-networking']});
  try {
    for (const width of [1360,390,320]) {
      const context=await browser.newContext({viewport:{width,height:width===1360?950:846},offline:true});
      const p=await context.newPage(), errors=[];
      p.on("pageerror",e=>{errors.push(e.message);console.error(e.message)});
      p.setDefaultTimeout(3500);
      async function capture(name){
        if(process.env.SHOTS)await p.screenshot({path:path.join(process.env.SHOTS,name+width+'.png')})
      }
      await p.goto(url);
      await p.waitForSelector('.item');await capture('home');
      assert.equal(await p.locator('.item').count(),29);
      await p.locator('.foundation .item').click();
      await p.locator('#ch0').waitFor();
      await p.waitForTimeout(80);await capture('intro');
      assert.equal(await p.locator('#ch0 .unit').count(),5);
      assert.equal(await p.locator('#ch0 .topic').count(),10);
      assert.equal(await p.locator('#drill0 .drill').count(),10);
      assert.equal(await p.locator('#drill0 details').count(),20);
      assert.equal(await p.locator('#drill0 details[open]').count(),0);
      await p.locator('#ch0 .jump a[href="#drill0"]').click();
      const ex=p.locator('#drill0 .drill').first();
      await ex.locator('summary').first().click();
      assert.equal(await ex.locator('details[open]').count(),1);
      await ex.locator('summary').last().click();
      assert.equal(await ex.locator('details[open]').count(),2);
      await p.waitForTimeout(80);await capture('exercises');
      await ex.locator('a[href="#s0.1.2"]').click();
      await p.waitForURL('**#s0.1.2');
      await p.locator('[data-read="0.1.2"]').click();
      await p.locator('[data-pin="0.1.2"]').click();
      await p.locator('[data-days="1"]').click();
      await p.reload();
      await p.locator('#ch0').waitFor();
      assert.equal(await p.locator('[data-read="0.1.2"]').getAttribute('aria-pressed'),'true');
      assert.equal(await p.locator('.pg progress').getAttribute('max'),'10');
      await p.locator('.pager a[href="#ch1"]').click();
      await p.locator('#ch1').waitFor();
      await p.locator('#ch1 .aside a[href="#s0.1.1"]').click();
      await p.locator('#ch0').waitFor();
      await p.locator('nav a[href="#review"]').click();
      await p.locator('[data-clear="0"]').waitFor();
      await p.locator('a.record[href="#s0.1.2"]').waitFor();
      await p.locator('nav a[href="#home"]').click();
      await p.locator('.foundation .item').waitFor();
      await p.locator('[data-group=star]').click();
      assert.equal(await p.locator('.item:visible').count(),12);
      await p.locator('[data-group=all]').click();
      await p.locator('.item[href="#ch1"]').click();
      await p.waitForSelector('#ch1');await capture('reader');
      const exportDownload=p.waitForEvent('download');
      await p.locator('[data-export="1"]').click();
      assert.equal((await exportDownload).suggestedFilename(),'Quant-1.md');
      await p.locator('nav a[href="#project"]').click();
      await p.locator('#A details').first().locator('summary').click();
      const before=p.waitForEvent('download');
      await p.locator('[download="A.py"]').click();
      assert.equal(fs.readFileSync(await (await before).path(),'utf8'),fs.readFileSync(path.join(__dirname,'../projects/A.py'),'utf8'));
      await p.goto(url+'#ch1'); await p.locator('#ch1').waitFor();
      assert.equal(await p.locator('#quiz1[open]').count(),0);
      await p.locator('#quiz1 summary').click();
      await p.locator('#quiz1[open]').waitFor();
      await p.locator('#quiz1 [data-opt]').first().click();
      await p.goto(url+'#quiz1');
      assert(await p.locator('.feedback').first().textContent());
      await p.locator('[data-pin]').first().click();
      await p.locator('[data-read]').first().click();
      await p.locator('#note').fill('验收记录 <模拟> & 数字');
      await p.locator('[data-days="3"]').click();
      await p.reload();await p.waitForSelector('#ch1');
      assert.equal(await p.locator('[data-read]').first().getAttribute('aria-pressed'),'true');
      await p.locator('#quiz1[open]').waitFor();
      assert.equal(await p.locator('#note').inputValue(),'验收记录 <模拟> & 数字');
      assert(await p.locator('.feedback').first().textContent());
      await p.locator('nav a[href="#review"]').click();
      await p.waitForSelector('[data-clear]');
      assert.equal(await p.locator('.record').count()>=3,true);
      await p.locator('#find').click();await p.locator('#keywords').fill('行业中性');
      await p.locator('#results a').first().click();await p.waitForSelector('.chapter-toc',{state:'attached'});
      if(width<900){await p.locator('#chapMenu').click();await p.locator('.chapter-toc').waitFor();await p.locator('#chapMenu').click()}
      await p.waitForTimeout(100);await capture('search');
      const stats=await p.evaluate(async()=>{
        const issues=[], links=new Set(), ids=new Set(['home','routes','project','practice','review','main','method','roles','weeks','first','interview','index','sample','solution','A','B','C']);
        function check(key){
          document.querySelectorAll('details').forEach(e=>e.open=true);
          if(document.documentElement.scrollWidth>innerWidth+2)issues.push([key,'page overflow',document.documentElement.scrollWidth]);
          document.querySelectorAll('[id]').forEach(e=>ids.add(e.id));
          document.querySelectorAll('a[href^="#"]').forEach(e=>links.add(e.hash.slice(1)));
          for (const a of document.querySelectorAll('a[download]')) {
            if(!a.href.startsWith('data:')||a.href.endsWith('undefined'))issues.push([key,'download',a.download])
          }
          for(const el of document.querySelectorAll('p, h3, h2, .text, .item, .topic, .unit, .answers button, .barinner, .body, .lab, summary')){
            if(el.closest('td,th,pre'))continue;
            if(el.scrollWidth>el.clientWidth+3&&el.clientWidth)issues.push([key,'overflow',el.tagName,el.textContent.slice(0,38),el.scrollWidth-el.clientWidth]);
          }
          const body=document.querySelector('main').innerText;
          if(/undefined|NaN|@@F|%%FRAG|\\mathrm|\$\$/.test(body))issues.push([key,'token',body.match(/.{0,16}(undefined|NaN|@@F|%%FRAG|\\mathrm|\$\$).{0,16}/)?.[0]]);
        }
        let count=0,m=0,topics=0;
        function open(key){history.replaceState(null,'','#'+key);navigate();check(key)}
        for(const id of ['home','routes','project','practice','review','ch0'])open(id);
        topics+=document.querySelectorAll('.topic').length;
        for(let i=1;i<=28;i++){
          open('ch'+i);
          if(!document.querySelector('article .aside a[href^="#s0."]'))issues.push([i,'foundation link']);
          const current=document.querySelectorAll('.topic').length;
          topics+=current;
          if(current!==document.querySelectorAll('.chapter-toc a[href^="#s"]').length||document.querySelectorAll('.quiz').length!==3||document.querySelectorAll('.drill').length!==2)issues.push([i,'content']);
          const shown=document.querySelector('#code'+i+' pre code').textContent.trim();
          const embedded=new TextDecoder().decode(Uint8Array.from(atob(document.querySelector('#code'+i+' [download]').href.split(',')[1]),c=>c.charCodeAt(0))).trim();
          if(shown!==embedded)issues.push([i,'display code differs']);
          const knob=document.getElementById('knob');
          for(const v of [knob.min,knob.max]){knob.value=v;knob.dispatchEvent(new Event("input"));if(/NaN|Infinity/.test(document.getElementById('lab'+i).innerHTML))issues.push([i,'lab']);}
          document.getElementById('restore').click();
          for(const q of document.querySelectorAll('.quiz')){
            q.querySelector('button').click();count++;
            if(!q.querySelector('.feedback').textContent||q.querySelectorAll('.right').length!==1)issues.push([i,'quiz']);
          }
          m+=document.querySelectorAll('math').length;
          document.querySelector('[data-retry]').click();
        }
        for(const id of links)if(!ids.has(id))issues.push(['missing',id]);
        if(topics!==156||count!==84)issues.push(['totals',topics,count]);
        return {topics,count,m,links:links.size,issues};
      });
      console.log(width,JSON.stringify(stats).slice(0,1500));
      await p.goto(url+'#lab11');await p.waitForSelector('#lab11');await p.waitForTimeout(150);await capture('lab');
      assert.match(await p.locator('#yval').textContent(),/2\.218/);
      await p.goto(url+'#s1.1.1');await p.waitForSelector('#ch1');await p.waitForTimeout(130);await capture('math');
      await p.locator('#theme').click();await capture('dark');
      await p.goto(url+'#sample');await p.waitForSelector('#sample');
      await p.locator('#solution summary').click();await capture('audit');
      const [out]=await Promise.all([p.waitForEvent('download'),p.locator('[download="daily_pnl.csv"]').click()]);
      assert.equal(fs.readFileSync(await out.path(),'utf8'),fs.readFileSync(path.join(__dirname,'../projects/audit/daily_pnl.csv'),'utf8'));
      // Load a pre-edit bookmark, reading marker and draft before testing redirects.
      await p.evaluate(()=>localStorage.setItem('quantzh.reader.1', JSON.stringify({
        started:'#s2.1.2',last:2,pins:{'2.1.2':true},done:{'2.1.2':true},notes:{2:'原有笔记'}
      })));
      await p.reload();
      await p.goto(url+'#home');
      await p.locator('.hero a[href="#s2.1.1"]').click();
      await p.locator('[data-pin="2.1.1"][aria-pressed=true]').waitFor();
      assert.equal(await p.locator('[data-read="2.1.1"]').getAttribute('aria-pressed'),'true');
      assert.equal(await p.locator('#note').inputValue(),'原有笔记');
      await p.locator('[data-pin="2.1.1"]').click();
      await p.reload();
      await p.waitForSelector('[data-pin="2.1.1"][aria-pressed=false]');
      await p.goto(url+'#reverse');
      await p.waitForURL('**#s13.2.2');
      const redirects = await p.evaluate(()=> {
        const aliases=parts
          .flatMap(p=>p.chs).flatMap(c=>c.units).flatMap(u=>u.rows)
          .flatMap(row=>(row.merged||[]).map(old=>['s'+old,'s'+row.id]));
        for(const [old,now] of aliases){
          history.replaceState(null,'','#'+old);navigate();
          if(location.hash!=='#'+now || !document.getElementById(now))throw Error('redirect '+old);
        }
        return aliases.length;
      });
      assert.equal(redirects,22);
      assert.deepEqual(errors,[]);
      if(stats.issues.length)process.exitCode=1;
      await context.close();
    }
  }finally{await browser.close()}
}
regression().catch(e=>{console.error(e);process.exitCode=1});

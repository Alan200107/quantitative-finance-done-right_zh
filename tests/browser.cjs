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
      assert.equal(await p.locator('.item').count(),14);
      await p.locator('.hero a[href="#fast"]').click();
      await p.locator('#fast').waitFor();
      await p.waitForTimeout(80);await capture('fast');
      assert.equal(await p.locator('#fast a[target="_blank"][href^="https://alan200107.github.io/"]').count(),4);
      await p.locator('#fast>.jump a[href="#screen"]').click();
      await p.locator('#screen').waitFor();
      await p.waitForTimeout(100);await capture('screen');
      assert.equal(await p.locator('#screen details[open]').count(),0);
      assert.equal(await p.locator('#screen .hint > summary:visible').count(),1);
      const hints=p.locator('#screen .hint > summary');
      for(let i=0;i<3;i++){
        await hints.nth(i).click();
        assert.equal(await p.locator('#screen .hint[open]').count(),i+1);
        assert.equal(await p.locator('#screen .grading[open]').count(),0);
      }
      await p.locator('#screen .grading summary').click();
      assert.equal(await p.locator('#screen .grading tbody tr').count(),4);
      await p.locator('#screen textarea').fill('试做 <7/8> 已改错');
      await p.reload();
      assert.equal(await p.locator('#screen textarea').inputValue(),'试做 <7/8> 已改错');
      assert.equal(await p.locator('#screen details[open]').count(),0);
      await p.locator('#screen>.jump a[href="#interview"]').click();
      await p.locator('#interview a[href="#screen"]').click();
      await p.locator('#screen>.jump a[href="#fast"]').click();
      await p.locator('#fast>.jump a[href="#quick"]').click();
      await p.waitForURL('**#quick');
      assert.equal(await p.locator('#quick details[open]').count(),0);
      const zip=p.waitForEvent('download');
      await p.locator('#quick > [download]').click();
      assert.equal((await zip).suggestedFilename(),'quant-blank.zip');
      await p.locator('#quick textarea').fill('先记截止 5 的预测 <B2>');
      await p.reload();
      assert.equal(await p.locator('#quick textarea').inputValue(),'先记截止 5 的预测 <B2>');
      await p.locator('#quick .solution summary').click();
      assert.equal(await p.locator('#quick .reference[open]').count(),0);
      await p.locator('#quick a[href="#versions"]').click();
      await p.waitForURL('**#versions');
      await p.locator('#panel3 #versions').waitFor();
      assert.match(await p.locator('#panel3').innerText(),/check_panel\.py --versions/);
      await p.reload();
      await p.waitForTimeout(120);await capture('versions');
      assert.equal(await p.locator('#panel details[open]').count(),0);
      await p.locator('nav a[href="#home"]').click();
      await p.locator('.hero a[href="#lunch"]').click();
      await p.waitForURL('**#lunch');
      await p.locator('#today a').waitFor();
      await p.waitForTimeout(80);await capture('lunch');
      assert.equal(await p.locator('#lunchtime li a').count(),12);
      if(width===390){
        await p.setViewportSize({width:375,height:812});
        assert.ok(await p.locator('#lunchtime').evaluate(e=>e.scrollWidth<=e.clientWidth+1));
        await p.setViewportSize({width:390,height:846});
      }
      const pick=()=>p.locator('#today a').getAttribute('href');
      const previous=await pick();
      await p.locator('#redraw').click();
      const chosen=await pick();
      assert.notEqual(previous,chosen);
      await p.reload();
      assert.equal(await pick(),chosen);
      assert.deepEqual(await p.evaluate(()=>state.done),{});
      await p.locator('#today a').click();
      await p.waitForURL('**'+chosen);
      await p.locator('[data-read="'+chosen.slice(2)+'"]').waitFor();
      await p.locator('nav a[href="#home"]').click();
      await p.locator('.hero a[href="#routes"]').click();
      await p.waitForSelector('#hours table');
      assert.equal(await p.locator('#hours>.text>.scrolltable tbody tr').count(),16);
      assert.match(await p.locator('#hours').innerText(),/79 小时/);
      assert.equal(await p.locator('#method table tbody tr').count(),10);
      assert.equal(await p.locator('#hours').evaluate(el=>el.querySelector('.scrolltable').scrollWidth<=el.clientWidth+1),true);
      await p.goto(url+'#weeks');
      await p.waitForURL('**#hours');
      await p.waitForTimeout(150);await capture('hours');
      await p.goto(url+'#setup');
      await p.waitForTimeout(170);await capture('setup');
      const blank=p.waitForEvent('download');
      await p.locator('#setup [download]').click();
      assert.equal((await blank).suggestedFilename(),'quant-blank.zip');
      await p.locator('#setup a[href="#diagnosis"]').click();
      await p.locator('#diagnosis a[href="#math7"]').click();
      await p.waitForURL('**#math7');
      await p.locator('#math7').waitFor();
      await p.locator('#math7 a[href="#math10"]').click();
      await p.waitForURL('**#math10');
      await p.locator('#math10 a[href="#basics"]').click();
      await p.locator('#basics').waitFor();
      await p.goto(url+'#method');
      await p.waitForTimeout(200);await capture('method');
      assert.ok(await p.locator('#method .scrolltable,#hours .scrolltable').evaluateAll(nodes=>nodes.every(el=>el.scrollWidth<=el.clientWidth+1)));
      await p.locator('nav a[href="#home"]').click();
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
      await p.locator('.pager a[href="#basics"]').click();
      await p.locator('#basics').waitFor();
      assert.equal(await p.locator('#basics details[open]').count(),0);
      await p.locator('#basics1 [data-draft]').fill('我的预测 <数字> & 理由');
      await p.locator('#basics1 [data-pin]').click();
      await p.locator('#basics1 [data-read]').click();
      await p.locator('#basics1 a[href="#basics2"]').click();
      await p.waitForURL('**#basics2');
      await p.reload();
      assert.equal(await p.locator('#basics1 textarea').inputValue(),'我的预测 <数字> & 理由');
      assert.equal(await p.locator('#basics1 [data-read]').getAttribute('aria-pressed'),'true');
      await p.locator('.solution summary').click();
      assert.equal(await p.locator('.reference[open]').count(),0);
      await p.locator('.reference summary').click();
      const ref=p.waitForEvent('download');
      await p.locator('.reference [download]').click();
      assert.equal((await ref).suggestedFilename(),'quant-reference.zip');
      await p.locator('.pager a[href="#chR1"]').click();
      await p.locator('#chR1').waitFor();
      await p.locator('#chR1 .aside a[href="#s0.2.2"]').click();
      await p.locator('#ch0').waitFor();
      await p.locator('nav a[href="#review"]').click();
      await p.locator('[data-clear="0"]').waitFor();
      await p.locator('a.record[href="#s0.1.2"]').waitFor();
      await p.locator('nav a[href="#home"]').click();
      await p.locator('.foundation .item').waitFor();
      for(const [group,n] of Object.entries({R:8,M:2,T:2,D:1,intro:1})){
        await p.locator('[data-group='+group+']').click();
        assert.equal(await p.locator('.item:visible').count(),n);
      }
      await p.locator('[data-group=all]').click();
      await p.locator('.item[href="#chR1"]').click();
      await p.waitForSelector('#chR1');await capture('reader');
      const exportDownload=p.waitForEvent('download');
      await p.locator('[data-export="R1"]').click();
      assert.equal((await exportDownload).suggestedFilename(),'Quant-R1.md');
      await p.locator('nav a[href="#project"]').click();
      await p.locator('#A').waitFor();
      for (const [key,section] of [['A','pair'],['C','monitor'],['B','chD1']]){
        assert.equal(await p.locator('#'+key+'>.jump a[href="#'+section+'"]').count(),1);
      }
      assert.equal(await p.locator('#A details[open]').count(),0);
      await p.locator('#solution summary').click();
      for(const script of ['projects/A.py','projects/B.py','projects/C.py','examples/core04.py','projects/audit/daily_pnl.csv','projects/audit/任务单.md']){
        const before=p.waitForEvent('download');
        await p.locator('[download="'+path.basename(script)+'"]').click();
        assert.deepEqual(fs.readFileSync(await (await before).path()),fs.readFileSync(path.join(__dirname,'..',script)));
      }
      await p.goto(url+'#chR1'); await p.locator('#chR1').waitFor();
      assert.equal(await p.locator('#quizR1[open]').count(),0);
      await p.locator('#quizR1 summary').click();
      await p.locator('#quizR1[open]').waitFor();
      await p.locator('#quizR1 [data-opt]').first().click();
      await p.goto(url+'#quizR1');
      assert(await p.locator('.feedback').first().textContent());
      await p.locator('[data-pin]').first().click();
      await p.locator('[data-read]').first().click();
      await p.locator('#note').fill('验收记录 <模拟> & 数字');
      await p.locator('[data-days="3"]').click();
      await p.reload();await p.waitForSelector('#chR1');
      assert.equal(await p.locator('[data-read]').first().getAttribute('aria-pressed'),'true');
      await p.locator('#quizR1[open]').waitFor();
      assert.equal(await p.locator('#note').inputValue(),'验收记录 <模拟> & 数字');
      assert(await p.locator('.feedback').first().textContent());
      await p.locator('nav a[href="#review"]').click();
      await p.waitForSelector('[data-clear]');
      assert.equal(await p.locator('.record').count()>=3,true);
      await p.locator('#find').click();await p.locator('#keywords').fill('行业中性');
      await p.locator('#results a').first().click();await p.waitForSelector('.chapter-toc',{state:'attached'});
      if(width<900){await p.locator('#chapMenu').click();await p.locator('.chapter-toc').waitFor();await p.locator('#chapMenu').click()}
      await p.waitForTimeout(100);await capture('search');
      await p.goto(url+'#panel2');
      await p.locator('#panel2').waitFor();
      await p.waitForTimeout(150);await capture('panel');
      await p.locator('nav a[href="#home"]').click();
      await p.locator('.hero a[href="#panel2"]').click();
      await p.waitForURL('**#panel2');
      await p.locator('#find').click();
      for (const [term,id] of [['Spearman','s3.1'],['FWER','s5.1'],['GARCH','s6.4'],
                                ['固定四叶树','sM1.4'],['Walk-forward','train1'],['浅层分类树','train2']]) {
        await p.locator('#keywords').fill(term);
        assert.equal(await p.locator('#results a[href="#'+id+'"]').count(),1,term);
      }
      await p.locator('#keywords').fill('hac_cov');
      await p.locator('#results a[href="#factors2"]').click();
      await p.waitForURL('**#factors2');
      await p.locator('#factors2').waitFor();
      await p.locator('#factors3 a[href="#data"]').click();
      await p.waitForURL('**#data');
      assert.equal(await p.locator('#data a[href^="https://mba.tuck.dartmouth.edu/"]').count(),1);
      const stats=await p.evaluate(async()=>{
        const issues=[], links=new Set(), ids=new Set(['home','map','routes','project','practice','review','main','method','roles','hours','first','interview','index','sample','solution','A','B','C']);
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
        for(const id of ['home','routes','fast','screen','project','practice','review',...Object.keys(guide.steps),'ch0'])open(id);
        topics+=document.querySelectorAll('.topic').length;
        for(const i of parts.flatMap(part=>part.chs.map(c=>c.n))){
          const ends={R2:'#panel',R8:'#execution',M1:'#train',T2:'#B',M2:'#C',D1:'#board'};
          open('ch'+i);
          if(!document.querySelector('article .kicker').textContent.includes('约 '+guide.durations[i]+' 小时'))issues.push([i,'duration']);
          if(ends[i]&&document.querySelector('.pager a:last-child').hash!==ends[i])issues.push([i,'track ending']);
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
        for(const c of chapters)for(const r of rows(c)){
          const key='s'+r.id;
          history.replaceState(null,'','#'+key);
          navigate();
          if(!document.getElementById(key)||location.hash!=='#'+key)issues.push(['bookmark',key]);
        }
        for(const id of links)if(!ids.has(id))issues.push(['missing',id]);
        if(topics!==75||count!==39)issues.push(['totals',topics,count]);
        return {topics,count,m,links:links.size,issues};
      });
      console.log(width,JSON.stringify(stats).slice(0,1500));
      await p.goto(url+'#lab11');await p.waitForSelector('#labR4');await p.waitForTimeout(150);await capture('lab');
      assert.match(await p.locator('#yval').textContent(),/2\.218/);
      await p.goto(url+'#s1.1.1');await p.waitForSelector('#chR1');await p.waitForTimeout(130);await capture('math');
      await p.locator('#theme').click();await capture('dark');
      await p.goto(url+'#sample');await p.waitForSelector('#sample');
      await p.locator('#solution summary').click();await capture('audit');
      const [out]=await Promise.all([p.waitForEvent('download'),p.locator('[download="daily_pnl.csv"]').click()]);
      assert.equal(fs.readFileSync(await out.path(),'utf8'),fs.readFileSync(path.join(__dirname,'../projects/audit/daily_pnl.csv'),'utf8'));
      const backup=await p.evaluate(()=>{
        const old=JSON.stringify({started:'#sT2.4',last:'T2',pins:{'T2.4':true},done:{'T2.4':true},
          notes:{T2:'旧笔记'},due:{T2:456},answers:{'1-0':2}});
        localStorage.removeItem('quantzh.reader.3');
        localStorage.setItem('quantzh.reader.2',old);
        return old;
      });
      await p.reload();
      await p.goto(url+'#home');
      await p.locator('.hero a[href="#sT2.4"]').click();
      await p.locator('[data-pin="T2.4"][aria-pressed=true]').waitFor();
      assert.equal(await p.locator('#note').inputValue(),'旧笔记');
      await p.locator('#note').fill('新笔记');
      assert.equal(await p.evaluate(()=>localStorage.getItem('quantzh.reader.2')),backup);
      assert.equal(await p.evaluate(()=>JSON.parse(localStorage.getItem('quantzh.reader.3')).notes.T2),'新笔记');
      await p.goto(url+'#home');
      await p.locator('.hero').waitFor();
      // Simulate a reader upgrading on the same device. Keep their v1 backup intact.
      await p.evaluate(()=>{
        localStorage.removeItem('quantzh.reader.3');
        localStorage.removeItem('quantzh.reader.2');
        localStorage.setItem('quantzh.reader.1',JSON.stringify({
          started:'#s2.1.2',last:2,pins:{'2.1.2':true,'4.2.1':true},done:{'2.1.2':true},
          notes:{2:'原有笔记',27:'第二份笔记',4:'白板草稿',24:'评审记录'},
          due:{2:300,27:200,4:250},answers:{'1-0':2,'24-0':1}
        }));
      });
      await p.reload();
      await p.goto(url+'#home');
      await p.locator('.hero a[href="#sT2.1"]').click();
      await p.locator('[data-pin="T2.1"][aria-pressed=true]').waitFor();
      assert.equal(await p.locator('[data-read="T2.1"]').getAttribute('aria-pressed'),'true');
      assert.match(await p.locator('#note').inputValue(),/原有笔记[\s\S]*第二份笔记/);
      await p.locator('[data-pin="T2.1"]').click();
      await p.reload();
      await p.waitForSelector('[data-pin="T2.1"][aria-pressed=false]');
      await p.goto(url+'#review');
      await p.locator('[data-clear="board4"]').waitFor();
      assert.equal(await p.locator('[data-unpin="board4"]').count(),1);
      const report=p.waitForEvent('download');
      await p.locator('[data-export=all]').click();
      const md=fs.readFileSync(await (await report).path(),'utf8');
      assert(md.includes('白板草稿')&&md.includes('评审记录')&&md.includes('第二份笔记'));
      const saved=await p.evaluate(()=>JSON.parse(localStorage.getItem('quantzh.reader.3')));
      assert.equal(await p.evaluate(()=>JSON.parse(localStorage.getItem('quantzh.reader.1')).notes[2]),'原有笔记');
      assert.equal(saved.due.T2,200);
      assert.deepEqual(saved.answers,{'1-0':2});
      await p.goto(url+'#reverse');
      await p.waitForURL('**#s3.3');
      for(const [old,now] of [['ch4','board4'],['ch24','audit'],['s13.2.2','s3.3'],['ch28','chD1']]){
        await p.goto(url+'#'+old);
        await p.waitForURL('**#'+now);
        await p.waitForFunction(key=>document.getElementById(key)!=null,now);
      }
      const redirects = await p.evaluate(()=> {
        for(const [old,now] of moved){
          history.replaceState(null,'',old);navigate();
          if(location.hash!==now || !document.getElementById(now.slice(1)))throw Error('redirect '+old);
        }
        return moved.size;
      });
      assert.equal(redirects,28*13+9);
      console.log(width,redirects,'处旧地址和两代阅读记录通过');
      if(width===390){
        // 同一份离线 HTML 打开两次。后写入的旧页面不能冲掉另一页的最新笔记。
        await p.goto(url+'#quick');
        const stale=await context.newPage();
        await stale.goto(url+'#quick');
        await p.locator('#quick textarea').fill('新笔记留在原设备');
        await stale.locator('#quick textarea').fill('另一页需要导出的草稿');
        await stale.goto(url+'#review');
        await stale.locator('[data-export=all]').waitFor();
        assert.match(await stale.locator('#main .task').first().innerText(),/暂停保存/);
        const download=async page=>{
          const [file]=await Promise.all([page.waitForEvent('download'),page.locator('[data-export=all]').click()]);
          return [file.suggestedFilename(),fs.readFileSync(await file.path(),'utf8')];
        };
        const [a,mdA]=await download(stale);
        assert.ok(mdA.includes('另一页需要导出的草稿')&&mdA.includes('#quick'));
        await p.reload();
        assert.equal(await p.locator('#quick textarea').inputValue(),'新笔记留在原设备');
        await p.goto(url+'#review');
        const [b,mdB]=await download(p);
        assert.notEqual(a,b);
        assert.ok(mdB.includes('新笔记留在原设备')&&!mdB.includes('另一页需要导出的草稿'));
        const damaged='{"notes":{"quick":"尚可找回"';
        await p.evaluate(raw=>localStorage.setItem('quantzh.reader.3',raw),damaged);
        await p.reload();
        await p.goto(url+'#quick');
        await p.locator('#quick textarea').fill('本页临时内容');
        assert.equal(await p.evaluate(()=>localStorage.getItem('quantzh.reader.3')),damaged);
        console.log('旧标签页与损坏记录保护、分开导出通过');

        // 无内容版本的旧记录。修订题须手动确认，选做题和代码示例不能重置阅读进度。
        const prior={done:{'6.2':true,'6.3':true,'8.4':true,panel3:true,factors2:true},
          notes:{screen:'旧自评 7/8',factors2:'旧验算 <HAC>'},pins:{factors2:true},
          answers:{'1-0':2},due:{R6:12345},started:'#factors2'};
        await p.evaluate(s=>localStorage.setItem('quantzh.reader.3',JSON.stringify(s)),prior);
        await p.reload();
        await p.goto(url+'#review');
        await p.locator('a.record[href="#factors2"]').waitFor();
        assert.match(await p.locator('#main .task b').innerText(),/2 \/ 75 .*1 \/ 24 .*已答 1 题/);
        const [,before]=await download(p);
        assert.match(before,/\[ \] 6\.2 .*待复测/);
        assert.match(before,/\[x\] 8\.4 /);
        for(const value of ['待复测 近共线','旧验算 <HAC>','旧自评 7/8','#versions','#codeR8'])assert.ok(before.includes(value));
        await p.locator('details:has([data-checked="versions"]) summary').click();
        await p.locator('[data-checked="versions"]').click();
        await p.locator('a.record[href="#factors2"]').click();
        const read=p.locator('#factors2 [data-read]');
        assert.match(await read.innerText(),/复测后确认/);
        await p.locator('#factors2 [data-pin]').click();
        await p.locator('#factors2 [data-pin]').click();
        await p.reload();
        assert.equal(await read.getAttribute('aria-pressed'),'false');
        await read.click();
        await p.reload();
        assert.equal(await read.getAttribute('aria-pressed'),'true');
        await p.goto(url+'#review');
        await p.locator('a.record[href="#s6.2"]').click();
        await p.locator('[data-read="6.2"]').click();
        await p.reload();
        const savedNow=await p.evaluate(()=>JSON.parse(localStorage.getItem('quantzh.reader.3')));
        for(const key of ['done','pins','answers','notes','due'])assert.deepEqual(savedNow[key],prior[key]);
        assert.deepEqual(savedNow.recheck,{codeR8:true,screen:true});
        await p.goto(url+'#screen');
        assert.match(await p.locator('#screen .aside').innerText(),/旧自评只作历史记录/);
        assert.equal(await p.locator('#screen textarea').inputValue(),'旧自评 7/8');
        assert.equal(await p.locator('#screen details[open]').count(),0);
        await p.goto(url+'#review');
        const [,after]=await download(p);
        assert.ok(!after.includes('待复测')&&after.includes('[x] 6.2')&&after.includes('旧验算 <HAC>'));
        await p.locator('#find').click();
        await p.locator('#keywords').fill('核对 C.py 单次切分');
        assert.equal(await p.locator('#results a[href="#sM1.4"]').count(),1);
        await p.locator('#keywords').fill('加入乘积项在验证期');
        assert.equal(await p.locator('#results a[href="#sM1.4"]').count(),0);
        await p.locator('#close').click();
        console.log('旧读数与复测分开、逐项确认、笔记和导出、搜索隐藏答案通过');
        // 上一版本已经核对过的项目保持已核对。失效的续读位置不影响其他记录。
        await p.goto(url+'#home');
        await p.evaluate(()=>localStorage.setItem('quantzh.reader.3', JSON.stringify({
          started:3,notes:{R3:'保留旧笔记'},done:{panel2:true,pair3:true,'6.2':true},recheck:{}
        })));
        await p.reload();
        await p.locator('.hero a[href="#setup"]').waitFor();
        await p.goto(url+'#s3.1');
        assert.equal(await p.locator('#note').inputValue(),'保留旧笔记');
        await p.locator('.scrolltable').first().focus();
        await p.keyboard.press('ArrowRight');
        await p.waitForTimeout(75);
        assert.equal(p.url(),url+'#s3.1');
        await p.locator('#note').fill('\n\n这是正文');
        await p.reload();
        assert.equal(await p.locator('#note').inputValue(),'\n\n这是正文');
        const updated=await p.evaluate(()=>JSON.parse(localStorage.getItem('quantzh.reader.3')));
        assert.deepEqual(updated.recheck,{panel2:true,pair3:true,codeR3:true});
        await p.locator('#find').click();
        await p.locator('#keywords').fill('信号');
        await p.locator('#results a').first().waitFor();
        await p.locator('#keywords').dispatchEvent('keydown',{key:'Enter',isComposing:true});
        assert.ok(await p.locator('#keywords').isVisible());
        await p.locator('#close').click();
        await p.goto(url+'#A');
        await p.locator('#A').waitFor();
        await p.goto(url+'#home');
        await p.locator('.hero a[href="#A"]').waitFor();
        console.log('续读、笔记首行、表格方向键和中文输入法通过');
      }
      assert.deepEqual(errors,[]);
      if(stats.issues.length)process.exitCode=1;
      await context.close();
    }
  }finally{await browser.close()}
}
regression().catch(e=>{console.error(e);process.exitCode=1});

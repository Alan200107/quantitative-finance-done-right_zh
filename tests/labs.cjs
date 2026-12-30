const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const src = fs.readFileSync(require.resolve('../assets/labs.js'),'utf8');
const expected = {
  R1:-.6, R2:94, R3:.6, R4:Math.sqrt(4.92), R5:100*(1-.95**100),
  R6:3.4, R7:1, R8:-.2, M1:4, M2:.6,
  T1:100*(1-5*Math.exp(-2)), T2:-.014, D1:20/3,
};
const chapters = require('../source/outline.json').flatMap(p=>p.chs.map(c=>c.n));
assert.deepEqual(chapters,Object.keys(expected));

// 用另一种计算方式核对每个可达档位，尤其是分段点与边界。
function verify(id,x){
  switch(id){
    case 'R1':return (3*x-6*(100-x))/100;
    case 'R2':return Array.from({length:100},(_,t)=>t).filter(t=>t+1+x<=100).pop();
    case 'R3':{
      const y=[x-1,x+1,-x-1,1-x], z=[3,1,-1,-3];
      return z.reduce((s,v,i)=>s+v*y[i],0)/z.reduce((s,v)=>s+v*v,0);
    }
    case 'R4':{
      const times=Array(99+x).fill(0);
      for(let t=0;t<100;t++)for(let i=t;i<t+x;i++)times[i]++;
      return Math.sqrt(times.reduce((s,v)=>s+v*v,0)/(100*x));
    }
    case 'R5':return 100*Array.from({length:x}).reduce(s=>s+(1-s)*.05,0);
    case 'R6':return 1.8+x**2/10;
    case 'R7':return Math.min(...Array.from({length:x+1},(_,i)=>Math.sqrt(i*i+4*(100-i)**2)/100));
    case 'R8':return (80-40*x)/100;
    case 'M1':return [-1,1,1,-1].reduce((s,v)=>s+(2*v-x*v)**2,0)/4;
    case 'M2':return (3*x-6*(50-x))/100;
    case 'T1':{
      let p=Math.exp(-2),tail=0;
      for(let i=1;i<=60;i++){p*=2/i;if(i>x)tail+=p}
      return tail*100;
    }
    case 'T2':return ((100-x)-3*x)/10000;
    case 'D1':{
      const hi=Math.max(120-x,0),lo=Math.max(90-x,0);
      const delta=(hi-lo)/30, cash=lo-90*delta;
      return 100*delta+cash;
    }
  }
}
let checks=0;
// 通过实验的 HTML 和事件检查读者会看到的数值，不读取内部公式表。
for(const id of chapters){
  const elements = {};
  const lab = {$:selector=>elements[selector]??={}};
  vm.runInNewContext(src,lab);
  const html = lab.labHTML(id);
  const input = html.match(/<input\b[^>]*type="range"[^>]*>/)[0];
  const [min,max,step,start] = ['min','max','step','value'].map(k=>
    Number(input.match(new RegExp(k+'="([^"]+)"'))[1]));
  const count = Math.round((max-min)/step);
  assert(step>0 && min<max && start>=min && start<=max && Number.isSafeInteger(count),id);
  const knob = elements['#knob'] = {value:start};
  const result = ()=>parseFloat(elements['#yval'].textContent);
  lab.mountLab(id);
  assert.equal(result(),Number(expected[id].toFixed(4)),id+' 默认值');
  const outputs = new Set();
  for(let j=0;j<=count;j++){
    knob.value=min+j*step;
    knob.oninput();
    assert(Number.isFinite(result()),id+' '+knob.value);
    assert(Math.abs(result()-verify(id,knob.value))<=.00005001,id+' '+knob.value+' 输出 '+result());
    checks++;
    outputs.add(result());
    if(id==='T1' && knob.value===1)assert.equal(result(),59.3994);
    if(id==='R6' && knob.value===-4)assert.equal(result(),3.4);
    assert.doesNotMatch(elements['#graph'].innerHTML,/NaN|Infinity/,id);
  }
  assert(outputs.size>1,id+' 移动滑块时输出必须变化');
  elements['#restore'].onclick();
  assert.equal(Number(knob.value),start,id+' 复位');
  assert.equal(result(),Number(expected[id].toFixed(4)),id+' 复位后显示值');
}
console.log(chapters.length+' 个实验的默认数值、'+checks+' 个滑块数值、图形与复位通过');

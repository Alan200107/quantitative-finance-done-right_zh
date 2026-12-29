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
console.log(chapters.length+' 个实验的默认数值、滑块范围、图形与复位通过');

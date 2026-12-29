const assert = require('node:assert/strict');
const vm = require('node:vm');
const fs = require('node:fs');
const src = fs.readFileSync(require.resolve('../assets/labs.js'),'utf8');
const labs = vm.runInNewContext(src+'\nexperiments');
const expected = [-.6,60,.6,1/3,6,21,100*(1-5*Math.exp(-2)),Math.sqrt(.832),1000/14,Math.sqrt(.16),Math.sqrt(4.92),100*(1-.95**100),.6,50,3.375,3.4,0,94,-2,1,4,-.2,20,-.25,4,.6,-.014,20/3];
assert.equal(labs.length,28);
for(const [i,[,,,min,max,step,init,,,fn]] of labs.entries()){
  assert(Math.abs(fn(init)-expected[i])<1e-8,'初始值错误，章节 '+(i+1));
  for(let j=0;j<=Math.round((max-min)/step);j++)assert(Number.isFinite(fn(min+j*step)));
}
console.log('28 个实验的默认数值与滑块范围全部通过');

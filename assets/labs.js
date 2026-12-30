// 每个实验给定一个可移动的输入。曲线和数字共用同一公式。
const experiments={
 R1: ['胜率多少才打平？','胜率','%',0,100,1,60,'净损益','bp',x=>.09*x-6,'每笔赢 4 或亏 5，往返另付 1 bp。把胜率从 60% 调到 67%，找出符号改变的原因。'],
 R2: ['训练集该退几天？','持有期','日',1,20,1,5,'最晚信号日','日',h=>100-1-h,'第 100 日收盘训练，信号次日开盘买入，再过 h 日开盘卖出。退一步是为了等到入场。'],
 R3: ['什么时候全市场斜率会翻转？','行业收益偏移','bp',0,4,.1,2,'全市场斜率','',x=>(8*x-4)/20,'固定得分 (3,1,−1,−3)，两行业平均收益分别为正负该偏移，行业内残差始终为 (−1,1)。同行斜率始终是 −1。'],
 R4: ['重复使用同一天的代价','窗口长度','天',1,30,1,5,'标准误放大倍数','倍',h=>{let s=100*h;for(let k=1;k<h;k++)s+=2*(100-k)*(h-k);return Math.sqrt(s/(100*h))},'固定 100 个滚动窗口，日增量独立同方差。设为一天后，两种算法应一致。五天时算得的是标准误比，平方才是方差比。'],
 R5: ['不断试到显著会怎样？','独立试验','次',1,150,1,100,'至少一次误报','%',x=>100*(1-.95**x),'所有零假设为真，每次误报率 5%。若所有试验完全重复，同一条曲线还成立吗？'],
 R6: ['一次冲击怎样进入明天的预算？','今天的残差','',-8,8,.25,4,'明日条件方差','',x=>.2+.1*x*x+.8*2,'当前条件方差为 2。把今天的残差从 +4 换成 −4，观察这个模型能否区分冲击方向。'],
 R7: ['持仓上限会卡住最优解吗？','第一只持仓上限','%',0,100,1,60,'最小可行波动','%',x=>{let w=Math.min(x/100,.8);return Math.hypot(w,2*(1-w))},'两只资产不相关，波动率分别为 1% 和 2%。只做多且满仓，仅第一只有持仓上限。为什么上限放宽到 80% 以后不再改变结果？'],
 R8: ['毛收益能承受多高费率？','单位成交成本','bp',0,6,.1,2.5,'净收益','bp',x=>.8-.4*x,'毛收益 0.8 bp，买卖总额占净值 40%。费率乘买卖总额，注意与单边换手区分。'],
 M1: ['交互项能解释多少误差？','乘积项系数','',-1,5,.1,0,'四行均方误差','bp²',x=>(x-2)**2,'真实支付为 2 乘两个符号特征的乘积。截距和主效应取零。最小值对应的模型能自动推广到另一个时期吗？'],
 M2: ['触发回退前，先检查命中率','A 组赢的次数','次',0,50,1,40,'每次机会净贡献','bp',x=>(9*x-300)/100,'100 个机会只做 50 个 A，赢净赚 3，输净亏 6。将赢的次数降到 25，和全部空仓比较。'],
 T1: ['前面多一份，成交率差多少？','前方单量','份',0,9,1,2,'一秒内成交率','%',x=>{let p=Math.exp(-2),s=p;for(let k=1;k<=x;k++)s+=(p*=2/k);return 100*(1-s)},'对手单按每秒两笔的泊松过程到达，同价先到先得，无撤单，每次消耗一份。需要的到达数等于前方单量加一。'],
 T2: ['成交后，谁拿走了价差？','成交后知情概率','%',0,100,1,60,'卖方单股期望盯市损益','元',x=>.01-.04*x/100,'卖价 100.01，对手知情时中间价升至 100.04，否则维持 100。这里输入的是后验概率。'],
 D1: ['执行价穿过终价时会怎样？','执行价','元',70,140,1,100,'看涨期权价格','元',x=>(Math.max(0,120-x)+2*Math.max(0,90-x))/3,'忽略费用，零利率，允许借贷和分数股。当前股价 100，终价只有 120 或 90。移动执行价，比较两个拐点两侧的斜率。'],
};
function labHTML(n) {
 const [title,label,unit,min,max,step,init,out,ou,fn,desc]=experiments[n];
 return '<div class="lab"><small>动手实验</small><h3>'+title+'</h3><p>'+desc+'</p><div class="flex"><label for="knob">'+label+' <b id="xval"></b></label><button id="restore">复位</button></div><input type="range" id="knob" min="'+min+'" max="'+max+'" step="'+step+'" value="'+init+'"><div class="flex"><span>'+out+'</span><strong id="yval" aria-live="polite"></strong></div><div id="graph"></div></div>';
}
function mountLab(n){
 const [,label,unit,min,max,step,init,out,ou,fn]=experiments[n], knob=$('#knob');
 const values=Array.from({length:Math.round((max-min)/step)+1},(_,i)=>min+i*step), ys=values.map(fn);
 const lo=Math.min(0,...ys),hi=Math.max(0,...ys),x=v=>44+420*(v-min)/(max-min),y=v=>16+105*(hi-v)/(hi-lo||1);
 const fmt=v=>String(Number(v.toFixed(4)));
 const path=values.map((v,i)=> x(v)+','+y(fn(v))).join(' ');
 function draw(){
   const a=+knob.value,b=fn(a);
   $('#xval').textContent=fmt(a)+unit;$('#yval').textContent=fmt(b)+' '+ou;
   $('#graph').innerHTML='<svg viewBox="0 0 500 155" role="img" aria-label="'+label+'与'+out+'的关系，横轴从 '+min+' 到 '+max+'"><path d="M44 16 V121 M44 '+y(0)+' H464" stroke="currentColor" opacity=".42" fill="none"/><polyline points="'+path+'" stroke="var(--green)" fill="none" stroke-width="2.7"/><path d="M'+x(a)+' 121 V'+y(b)+'" stroke="var(--rust)" stroke-dasharray="4 3"/><circle cx="'+x(a)+'" cy="'+y(b)+'" r="5" fill="var(--rust)"/><g fill="currentColor" font-size="13"><text x="40" y="145">'+min+unit+'</text><text text-anchor="end" x="466" y="145">'+max+unit+'</text><text text-anchor="end" x="39" y="20">'+Number(hi.toFixed(2))+'</text><text text-anchor="end" x="39" y="124">'+Number(lo.toFixed(2))+'</text></g></svg>';
 }
 knob.oninput=draw;$('#restore').onclick=()=>{knob.value=init;draw()};draw();
}

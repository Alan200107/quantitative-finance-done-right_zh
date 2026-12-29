**A · 真实数据复跑，30 分钟。** 先在合成样本上通过检查，再固定 2010 年 1 月至 2024 年 12 月、美国五行业的 HiTec 市值加权含股息月收益和同月三因子。先预测控制规模和价值因子后截距会怎样变。同期回归只能解释已实现收益。

先读 [Kenneth French Data Library 使用条件](https://mba.tuck.dartmouth.edu/pages/faculty/Ken.French/data_library.html)。数据版权归 Eugene F. Fama 和 Kenneth R. French。按该站说明限学术式分析，可报告汇总统计，禁止再分发数据。不要提交原表、清洗后的月表或含数据的压缩包。若条件变化，按最新说明执行。

```sh
python practice/fetch_french.py
python practice/check_factors.py --csv practice/data/industry.csv
python practice/factors.py practice/data/industry.csv
```

只有第一行联网，会更新 `practice/data/` 的本地月表与来源记录。若 Python 无法下载，在官网手动下载 `5 Industry Portfolios` 和 `Fama/French 3 Factors` 两个普通月频 CSV 压缩包，用 `python practice/fetch_french.py --local 文件夹路径` 读取原名 ZIP。完全离线时用无参数的 `python practice/factors.py` 复核合成样本，在简报注明未完成真实复跑。

核对 180 个连续月份、百分数只除以 100 一次、行业收益只扣一次 RF。记录 `sources.json` 里的来源与校验值。数据可能修订，版本不同先检查差异。

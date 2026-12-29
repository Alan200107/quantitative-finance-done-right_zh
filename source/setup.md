用手机读题，在电脑编程。空白包与仓库二选一。终端停在同时含 `requirements.txt` 和 `practice/` 的目录。只做[闭卷模拟](#screen)和[四笔机会](#quick)用标准库即可。已装好依赖就激活原环境，直接运行最后一行。首次安装需联网或本地安装包。

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python practice/check_basics.py
```

Windows 命令行用 `py -3.12 -m venv .venv` 和 `.venv\Scripts\activate.bat` 替换前两行。打开新终端后重新激活。预留 30 分钟安装，30 分钟确认目录与解释器，30 分钟排错。

第一次看到「待实现」或 `NotImplementedError` 表示已进入待完成的函数。若出现 `ModuleNotFoundError`，先运行 `python -m pip --version` 核对解释器路径。若找不到文件，用 `python -c "import os; print(os.getcwd())"` 看当前目录。代码编辑器也要选择同一环境。

每次只改一个函数，保存后重跑。空白包不含答案。需要核对时把参考包解压到另一个目录，在那里运行带 `--reference` 的命令。不要关闭 Python 断言。

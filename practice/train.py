"""练习一。写下预判后补全三处，运行 python practice/check_train.py。"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier

from cases import COST, FOLDS, MODELS, score, validate_scores


def fit_predict(history, query, name):
    """本次重新拟合 name，按 query 的行序返回一维数组 P(win=1)。"""
    # history 含成熟标签 win，query 只含 x1、x2。候选规格见任务单。
    raise NotImplementedError("先拟合 linear，再补 cross 和 tree")


def metrics(rows, name):
    """返回 (全体 Brier, 覆盖率, 全部机会平均净 bp)，都不取整。"""
    validate_scores(rows, name)
    # 只在排名时用 rows[name].round(10)。同分按 asset 升序，每天只做两笔。
    raise NotImplementedError("给每个模型单独排队")


def walk_forward(dev):
    """返回 (逐行验证预测表, 胜者名称)。表须保留原列，追加 MODELS 三列。"""
    # FOLDS 每项为一组验证日。调用 score(history, block, fit_predict)。
    raise NotImplementedError("查每一折的成熟边界，再汇总选型")

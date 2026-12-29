"""练习一参考。由 python practice/check_train.py --reference 调用。"""
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier

from cases import COST, FOLDS, MODELS, score, validate_scores


def fit_predict(history, query, name):
    def features(frame):
        a, b = frame.x1, frame.x2
        cols = [a, b, a*b] if name == "cross" else [a, b]
        return np.column_stack(cols)

    if name == "tree":
        model = DecisionTreeClassifier(max_depth=2, min_samples_leaf=20, random_state=0)
    else:
        model = LogisticRegression(C=1, solver="newton-cholesky", tol=1e-10, max_iter=500)
    model.fit(features(history), history.win)
    return model.predict_proba(features(query))[:, 1]


def metrics(rows, name):
    validate_scores(rows, name)
    brier = ((rows[name] - rows.win)**2).mean()
    ranked = rows.assign(key=rows[name].round(10)).sort_values(
        ["day", "key", "asset"], ascending=[True, False, True])
    trades = ranked.groupby("day").head(2)
    return brier, len(trades)/len(rows), (9*trades.win - 5 - COST).sum()/len(rows)


def walk_forward(dev):
    blocks = []
    for dates in FOLDS:
        history = dev.loc[dev.maturity <= dates[0]]
        block = dev.loc[dev.day.isin(dates)]
        blocks.append(score(history, block, fit_predict))
    out = pd.concat(blocks)
    winner = min(MODELS, key=lambda m: metrics(out, m)[0])
    return out, winner

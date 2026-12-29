"""只在显式运行时联网，仅供本地学术式分析。请勿分发数据。"""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re
import urllib.request
from zipfile import ZipFile

TERMS = "https://mba.tuck.dartmouth.edu/pages/faculty/Ken.French/data_library.html"
BASE = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/"
ARCHIVES = ("5_Industry_Portfolios_CSV.zip", "F-F_Research_Data_Factors_CSV.zip")
MONTHS = [f"{year}{month:02}" for year in range(2010, 2025) for month in range(1, 13)]
OUTPUT = Path(__file__).resolve().parent / "data"


def parse(blob, industry):
    """读市值加权月表或因子月表，不能误用等权表和年表。"""
    with ZipFile(io.BytesIO(blob)) as archive:
        member, = [i for i in archive.infolist() if i.filename.lower().endswith(".csv")]
        if member.file_size > 5_000_000:
            raise ValueError("数据源尺寸异常")
        lines = archive.read(member).decode("utf-8-sig").splitlines()
    header = ["cnsmr", "manuf", "hitec", "hlth", "other"] if industry else ["mkt-rf", "smb", "hml", "rf"]
    records = csv.reader(lines)
    if industry:
        title = "average value weighted returns -- monthly"
        if not any(len(row) == 1 and row[0].strip().lower() == title for row in records):
            raise ValueError("找不到市值加权月表")
    for row in records:
        if not any(x.strip() for x in row):
            continue
        if [x.strip().lower() for x in row[1:]] == header:
            break
        if industry:  # 等权表列名相同，不能越过当前表头继续找。
            raise ValueError("市值加权月表列名异常")
    else:
        raise ValueError("找不到月表列名")
    result = {}
    for row in records:
        if not row or not re.fullmatch(r"\d{6}", row[0].strip()):
            break
        month = row[0].strip()
        if month not in MONTHS:
            continue
        if month in result or len(row) != len(header)+1:
            raise ValueError(f"{month} 重复或列数异常")
        values = [float(x) for x in row[1:]]
        if any(not math.isfinite(x) or x in (-99.99, -999) for x in values):
            raise ValueError(f"{month} 缺值，停止以免改变月份配对")
        result[month] = dict(zip(header, [x/100 for x in values]))
    if sorted(result) != MONTHS:
        raise ValueError("应有完整的 2010–2024 年 180 个月")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__+" 使用前请阅读 "+TERMS)
    parser.add_argument("--local", type=Path, help="已下载的两份原名 ZIP 所在目录，完全离线")
    args = parser.parse_args()
    metadata = {"terms": TERMS, "window": "2010-01..2024-12", "unit": "decimal",
                "industry": "HiTec, value weighted, monthly", "sources": []}
    tables = []
    for name in ARCHIVES:
        if args.local:
            blob = (args.local / name).read_bytes()
        else:
            with urllib.request.urlopen(BASE+name, timeout=30) as reply:
                blob = reply.read(2_000_000)
        tables.append(parse(blob, name == ARCHIVES[0]))
        metadata["sources"].append(dict(url=BASE+name, sha256=hashlib.sha256(blob).hexdigest()))
    industry, factors = tables
    OUTPUT.mkdir(exist_ok=True)
    target = OUTPUT / "industry.csv"
    with target.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["month","industry","rf","mkt_rf","smb","hml"])
        for key in MONTHS:
            row = factors[key]
            writer.writerow([key[:4]+"-"+key[4:],industry[key]["hitec"],row["rf"],
                             row["mkt-rf"],row["smb"],row["hml"]])
    metadata["csv_sha256"] = hashlib.sha256(target.read_bytes()).hexdigest()
    (OUTPUT/"sources.json").write_text(json.dumps(metadata, indent=2)+"\n",encoding="utf-8")
    print("本地研究样本已写入 practice/data/，共 180 个月。禁止再分发数据。")


if __name__ == "__main__":
    main()

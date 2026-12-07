"""Cube grain ngày cho dashboard quảng cáo Facebook. Usage: python -I compute_cubes.py <data_dir>"""
import json, sys
from pathlib import Path
import pandas as pd
d = pd.read_csv(Path(sys.argv[1]) / "fb_ads_clean.csv")
DIMS = ["date", "week", "branch", "product_line", "objective", "campaign", "adset"]
LAB = {"date": "Ngày", "week": "Tuần", "branch": "Chi nhánh", "product_line": "Dòng hoa", "objective": "Mục tiêu", "campaign": "Chiến dịch", "adset": "Nhóm quảng cáo"}
ORDER = {"branch": ["HEAD", "Q2", "Q7", "BR"], "objective": ["Tin nhắn", "Tương tác", "Tiếp cận"]}
wk = d[["week", "date"]].drop_duplicates().sort_values("date").week.drop_duplicates().tolist()
vals = {}
for c in DIMS:
    if c == "date": vals[c] = sorted(d.date.unique().tolist())
    elif c == "week": vals[c] = wk
    elif c in ORDER: assert set(ORDER[c]) == set(d[c].unique()); vals[c] = ORDER[c]
    else: vals[c] = sorted(d[c].unique().tolist())
MCOLS = {"spent": "spent", "impr": "impressions", "impr_k": "impr_k", "clicks": "link_clicks", "msgs": "messaging"}
for k, col, v in [("spent_tn", "spent", "Tin nhắn"), ("msgs_tn", "messaging", "Tin nhắn"), ("spent_tt", "spent", "Tương tác"), ("msgs_tt", "messaging", "Tương tác")]:
    d[k] = d[col].where(d["objective"] == v, 0)
    MCOLS[k] = k
g = d.groupby(DIMS, as_index=False)[list(MCOLS.values())].sum()
idx = {c: {v: i for i, v in enumerate(vals[c])} for c in DIMS}
cells = []
for r in g.itertuples(index=False):
    r = r._asdict()
    mv = [round(float(r[MCOLS[m]]), 3) if m == "impr_k" else int(r[MCOLS[m]]) for m in MCOLS]
    if any(mv): cells.append([idx[c][r[c]] for c in DIMS] + mv)
S = lambda label, fmt="int", direction=None, unit=None: {"type": "sum", "label": label, "format": fmt, "direction": direction, **({"unit": unit} if unit else {})}
measures = {
 "spent": S("Tiền chi", "compact"), "impr": S("Lượt hiển thị", "compact"), "impr_k": S("Nghìn lượt hiển thị", "dec1"),
 "clicks": S("Link click", "int"), "msgs": S("Số tin nhắn", "int", "up"),
 "cost_per_msg": {"type": "ratio", "label": "Chi phí mỗi tin nhắn", "format": "int", "direction": "down", "num": "spent", "den": "msgs", "guard": {"measure": "msgs", "min": 5}},
 "cpm": {"type": "ratio", "label": "CPM", "format": "int", "direction": "down", "num": "spent", "den": "impr_k", "guard": {"measure": "impr_k", "min": 1}},
 "ctr": {"type": "ratio", "label": "CTR", "format": "pct", "direction": "up", "num": "clicks", "den": "impr", "guard": {"measure": "impr", "min": 1000}},
 "cpc": {"type": "ratio", "label": "Chi phí mỗi link click", "format": "int", "direction": "down", "num": "spent", "den": "clicks", "guard": {"measure": "clicks", "min": 10}},
 "spent_tn": S("Tiền chi chiến dịch Tin nhắn", "compact"), "msgs_tn": S("Tin nhắn từ chiến dịch Tin nhắn", "int", "up"),
 "spent_tt": S("Tiền chi chiến dịch Tương tác", "compact"), "msgs_tt": S("Tin nhắn từ chiến dịch Tương tác", "int", "up"),
 "cost_per_msg_tn": {"type": "ratio", "label": "Chiến dịch Tin nhắn", "format": "int", "direction": "down", "num": "spent_tn", "den": "msgs_tn", "guard": {"measure": "msgs_tn", "min": 5}},
 "cost_per_msg_tt": {"type": "ratio", "label": "Chiến dịch Tương tác", "format": "int", "direction": "down", "num": "spent_tt", "den": "msgs_tt", "guard": {"measure": "msgs_tt", "min": 5}},
 "msg_per_k": {"type": "ratio", "label": "Tin nhắn trên 1.000 lượt hiển thị", "format": "dec2", "direction": "up", "num": "msgs", "den": "impr_k", "guard": {"measure": "impr_k", "min": 1}},
}
out = {"as_of": d.date.max(), "dims": {c: {"label": LAB[c], "values": vals[c]} for c in DIMS},
       "dim_meta": {"date": {"ordered": True}, "week": {"ordered": True, "partial": [wk[0], wk[-1]]}},
       "measures": measures, "cubes": {"ads": {"dims": DIMS, "measure_cols": list(MCOLS), "cells": cells}}}
json.dump(out, open(Path(__file__).parent / "04_cubes.json", "w"), ensure_ascii=False, separators=(",", ":"))
print(len(cells), wk)

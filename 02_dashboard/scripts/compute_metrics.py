"""Scalar toàn kỳ, neo để kiểm tổng cube. Usage: python -I compute_metrics.py <data_dir>"""
import json, sys
from pathlib import Path
import pandas as pd
d = pd.read_csv(Path(sys.argv[1]) / "fb_ads_clean.csv")
base = {"spent": d.spent.sum(), "impr": d.impressions.sum(), "impr_k": d.impr_k.sum(), "clicks": d.link_clicks.sum(), "msgs": d.messaging.sum()}
for k, col, v in [("spent_tn", "spent", "Tin nhắn"), ("msgs_tn", "messaging", "Tin nhắn"), ("spent_tt", "spent", "Tương tác"), ("msgs_tt", "messaging", "Tương tác")]:
    base[k] = d.loc[d.objective == v, col].sum()
base = {k: float(v) for k, v in base.items()}
ratios = {"cost_per_msg": ("spent", "msgs"), "cpm": ("spent", "impr_k"), "ctr": ("clicks", "impr"), "cpc": ("spent", "clicks"), "msg_per_k": ("msgs", "impr_k"), "cost_per_msg_tn": ("spent_tn", "msgs_tn"), "cost_per_msg_tt": ("spent_tt", "msgs_tt")}
sc = {k: {"value": v} for k, v in base.items()}
sc.update({k: {"value": base[a] / base[b]} for k, (a, b) in ratios.items()})
json.dump({"as_of": d.date.max(), "scalars": sc}, open(Path(__file__).parent / "04_metrics_computed.json", "w"), ensure_ascii=False, indent=1)
print({k: round(v["value"], 4) for k, v in sc.items()})

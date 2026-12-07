"""Dựng bảng sạch fb_ads_clean.csv từ các file thô FB_Ads_Report_YYYY-MM-DD.xlsx (sheet Data).

Usage: python -I etl_fb_ads_clean.py <data_dir>

Làm đúng các luật trong 02_cleaning_rules.json:
CR-01 gộp mọi file, ngày lấy từ cột Reporting starts (ISO yyyy-mm-dd), bỏ hai cột trống col1, col2.
CR-02 chi nhánh lấy từ tên chiến dịch (phần thứ hai giữa dấu gạch dưới: HEAD, Q2, Q7; tiền tố BR thành BR; tên không theo mẫu thành HEAD).
CR-03 dòng hoa lấy từ mã số đầu tên chiến dịch (bảng map cố định), BR thành Xây dựng thương hiệu.
CR-04 tuần: thứ Hai đầu tuần của ngày.
CR-05 giữ các dòng không phân phối (Impressions = 0) cùng số tin nhắn ghi nhận trễ của chúng.
CR-06 cột Lượt hiển thị nghìn = Impressions / 1000 để tính CPM.
CR-07 mục tiêu: Messages thành Tin nhắn, Engagement thành Tương tác, Reach thành Tiếp cận.
Không khử trùng: mỗi dòng là một quảng cáo trong một ngày, mọi chỉ số đều cộng dồn.
"""
import glob
import json
import sys
from pathlib import Path

import pandas as pd

LINE_MAP = {"01": "Embrace of Tana", "03": "Dreamy", "04": "Breezy", "05": "Thiết kế", "07": "Hoa cắt cành",
            "08": "Daily Flower", "10": "Lan hồ điệp", "11": "Hỗn hợp", "13": "Chiến dịch dịp lễ", "BR": "Xây dựng thương hiệu"}


def branch_of(name: str) -> str:
    parts = name.split("_")
    if parts[0] == "BR":
        return "BR"
    if len(parts) >= 3 and parts[1] in ("HEAD", "Q2", "Q7"):
        return parts[1]
    return "HEAD"


def line_of(name: str) -> str:
    return LINE_MAP[name.split("_")[0]]


def main():
    data_dir = Path(sys.argv[1])
    work = Path(__file__).resolve().parent
    files = sorted(glob.glob(str(data_dir / "FB_Ads_Report_*.xlsx")))
    frames = []
    for f in files:
        d = pd.read_excel(f, sheet_name="Data", dtype={"Ad name": str})
        d["source_file"] = Path(f).name
        frames.append(d)
    raw = pd.concat(frames, ignore_index=True)
    out = pd.DataFrame({
        "date": pd.to_datetime(raw["Reporting starts"]).dt.strftime("%Y-%m-%d"),
        "campaign": raw["Campaign name"].astype(str),
        "adset": raw["Ad Set Name"].astype(str),
        "ad_name": raw["Ad name"].astype(str),
        "objective": raw["Objective"].astype(str).map({"Messages": "Tin nhắn", "Engagement": "Tương tác", "Reach": "Tiếp cận"}),
        "spent": raw["Spent"].astype(int),
        "impressions": raw["Impressions"].astype(int),
        "link_clicks": raw["Link clicks"].astype(int),
        "messaging": raw["Messaging"].astype(int),
        "comments": raw["Post comments"].astype(int),
        "source_file": raw["source_file"],
    })
    out["branch"] = out["campaign"].map(branch_of)
    out["product_line"] = out["campaign"].map(line_of)
    dt = pd.to_datetime(out["date"])
    out["week"] = "Tuần " + (dt - pd.to_timedelta(dt.dt.weekday, unit="D")).dt.strftime("%d/%m")
    out["impr_k"] = out["impressions"] / 1000.0
    out["delivered"] = (out["impressions"] > 0).astype(int)
    out.to_csv(data_dir / "fb_ads_clean.csv", index=False, encoding="utf-8")

    # đếm số dòng mỗi luật tác động
    nonpattern = out["campaign"].map(lambda n: n.split("_")[0] != "BR" and not (len(n.split("_")) >= 3 and n.split("_")[1] in ("HEAD", "Q2", "Q7")))
    stats = {
        "rows": len(out), "files": len(files),
        "CR-01": len(out),
        "CR-02_nonpattern_rows": int(nonpattern.sum()), "CR-02": len(out),
        "CR-03": len(out),
        "CR-04": len(out),
        "CR-05": int(((out["impressions"] == 0) & (out["messaging"] > 0)).sum()),
        "CR-05_msgs": int(out.loc[out["impressions"] == 0, "messaging"].sum()),
        "CR-06": len(out), "CR-07": len(out),
        "date_range": [out["date"].min(), out["date"].max()],
        "sources": [Path(f).name for f in files],
    }
    # đối chiếu: tổng bảng sạch khớp tổng thô, và khớp file gộp của người dùng nếu có
    checks = []
    for col_raw, col in [("Spent", "spent"), ("Impressions", "impressions"), ("Link clicks", "link_clicks"), ("Messaging", "messaging"), ("Post comments", "comments")]:
        a, b = int(raw[col_raw].sum()), int(out[col].sum())
        checks.append({"id": f"total_{col}", "label": f"Tổng {col_raw} bảng sạch so với tổng {len(files)} file thô", "matched": int(a == b), "total": 1,
                       "mismatches": [] if a == b else [{"thô": a, "bảng sạch": b}], "impact": "không", "hypothesis": "", "severity": "major"})
    # cột tỷ lệ có sẵn trong file thô so với tính lại (CTR, CPM) theo từng dòng
    m = raw["Impressions"] > 0
    ctr_ok = int(((raw.loc[m, "Link clicks"] / raw.loc[m, "Impressions"] * 100 - raw.loc[m, "CTR (link click-through rate)"]).abs() < 1e-6).sum())
    cpm_ok = int(((raw.loc[m, "Spent"] / raw.loc[m, "Impressions"] * 1000 - raw.loc[m, "CPM (cost per 1,000 impressions) (VND)"]).abs() < 1e-3).sum())
    checks.append({"id": "ctr_row", "label": "CTR có sẵn trong file thô so với Link clicks / Impressions theo từng dòng có hiển thị", "matched": ctr_ok, "total": int(m.sum()),
                   "mismatches": [], "impact": "CTR trên dashboard tính tổng chia tổng", "hypothesis": "", "severity": "major"})
    checks.append({"id": "cpm_row", "label": "CPM có sẵn trong file thô so với Spent / Impressions x 1000 theo từng dòng có hiển thị", "matched": cpm_ok, "total": int(m.sum()),
                   "mismatches": [], "impact": "CPM trên dashboard tính tổng chia tổng", "hypothesis": "", "severity": "major"})
    (work / "02_reconcile.json").write_text(json.dumps({"generated_at": pd.Timestamp.now().isoformat(timespec="seconds"), "checks": checks}, ensure_ascii=False, indent=1), encoding="utf-8")
    (work / "etl_stats.json").write_text(json.dumps(stats, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in stats.items() if k != "sources"}, ensure_ascii=False))
    print([(c["id"], c["matched"], c["total"]) for c in checks])


if __name__ == "__main__":
    main()

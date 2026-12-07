"""
Gộp tất cả file FB_Ads_Report_*.xlsx trong thư mục 00_Raw thành 1 file.

Cách dùng (chạy lại mỗi khi thêm file mới vào 00_Raw):
    python gop_file_raw.py

Cần cài: pip install pandas openpyxl
Script đặt trong thư mục 01_Tong_hop, đọc file từ ../00_Raw.
File gốc trong 00_Raw KHÔNG bị sửa.
"""
from pathlib import Path
import pandas as pd

THU_MUC_SCRIPT = Path(__file__).resolve().parent
THU_MUC_RAW = THU_MUC_SCRIPT.parent / "00_Raw"
FILE_KET_QUA = THU_MUC_SCRIPT / "FB_Ads_Tong_hop.xlsx"

files = sorted(THU_MUC_RAW.glob("FB_Ads_Report_*.xlsx"))
files = [f for f in files if not f.name.startswith("~$")]  # bỏ file tạm khi Excel đang mở
if not files:
    raise SystemExit(f"Không thấy file nào trong {THU_MUC_RAW}")

bang = []
kiem_tra = []
cot_chuan = None

for f in files:
    df = pd.read_excel(f, sheet_name=0, dtype={"Ad name": str})
    df = df.dropna(how="all")                       # bỏ dòng trống hoàn toàn

    # Kiểm tra mọi file có cùng cột với file đầu tiên
    if cot_chuan is None:
        cot_chuan = list(df.columns)
    elif list(df.columns) != cot_chuan:
        raise SystemExit(f"File {f.name} có cột khác file đầu tiên, hãy kiểm tra lại.")

    df["Source file"] = f.name                      # cột nguồn: dòng này đến từ file nào
    bang.append(df)
    kiem_tra.append({"File": f.name, "So dong": len(df), "Tong Spent": df["Spent"].sum()})

tong = pd.concat(bang, ignore_index=True)

# Bỏ 2 cột col1, col2 nếu chúng trống hoàn toàn
for c in ["col1", "col2"]:
    if c in tong.columns and tong[c].isna().all():
        tong = tong.drop(columns=c)

tong["Reporting starts"] = pd.to_datetime(tong["Reporting starts"]).dt.date

# Bảng kiểm chứng: tổng số dòng các file phải bằng số dòng bảng gộp
kt = pd.DataFrame(kiem_tra)
kt.loc[len(kt)] = {"File": "TỔNG các file", "So dong": kt["So dong"].sum(), "Tong Spent": kt["Tong Spent"].sum()}
kt.loc[len(kt)] = {"File": "Bảng gộp", "So dong": len(tong), "Tong Spent": tong["Spent"].sum()}
assert kt.iloc[-2]["So dong"] == kt.iloc[-1]["So dong"], "Số dòng không khớp!"

with pd.ExcelWriter(FILE_KET_QUA, engine="openpyxl") as w:
    tong.to_excel(w, sheet_name="Data", index=False)
    kt.to_excel(w, sheet_name="Kiem_tra", index=False)

print(f"Đã gộp {len(files)} file, {len(tong)} dòng -> {FILE_KET_QUA}")

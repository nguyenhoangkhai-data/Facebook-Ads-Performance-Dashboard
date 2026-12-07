"""Sinh 02_cleaning_rules.json từ etl_stats.json (số dòng đếm bằng code trong etl_fb_ads_clean.py)."""
import json
st = json.load(open("etl_stats.json"))
vn = lambda x: f"{x:,.0f}".replace(",", ".")
import pandas as pd
_d = pd.read_csv("../data_raw/fb_ads_clean.csv"); SP = int(_d.spent.sum()); MS = int(_d.messaging.sum())
keep = SP / MS; drop = SP / (MS - st["CR-05_msgs"])
doc = {
 "clean_tables": [{"name": "fb_ads_clean", "file": "fb_ads_clean.csv", "built_by": "etl_fb_ads_clean.py",
   "grain": "một dòng là một quảng cáo trong một ngày, giữ nguyên mọi dòng của file thô, không khử trùng",
   "sources": [f"{f}: Data" for f in st["sources"]]}],
 "rules": [
  {"id": "CR-01", "table": "fb_ads_clean", "type": "convert", "applied": True,
   "text": "Gộp sheet Data của mọi file FB_Ads_Report_YYYY-MM-DD.xlsx thành một bảng, giữ mọi dòng. Cột date là cột Reporting starts dạng yyyy-mm-dd. Lấy các cột Campaign name, Ad Set Name, Ad name (đọc dạng chữ), Objective, Spent, Impressions, Link clicks, Messaging, Post comments; bỏ hai cột trống col1, col2 và không dùng các cột tỷ lệ có sẵn (CTR, CPC, CPM, Frequency, Cost per 1,000 people reached, Cost per conversion), Reach và ba cột chuyển đổi.",
   "why": "Mỗi file là báo cáo một ngày; các cột tỷ lệ có sẵn là tỷ lệ từng dòng nên phải tính lại tổng chia tổng; Reach không cộng được; cột chuyển đổi toàn 0.",
   "from_issue": ["QI-FB-04", "QI-FB-05", "QI-FB-06", "QI-FB-07", "QI-FB-14"], "rows_affected": st["CR-01"], "metrics_affected": ["spent", "impr", "clicks", "msgs"], "status": "ai_inferred"},
  {"id": "CR-02", "table": "fb_ads_clean", "type": "derive", "applied": True,
   "text": "Cột branch (chi nhánh) lấy từ Campaign name tách theo dấu gạch dưới: nếu phần đầu là BR thì branch là BR; nếu phần thứ hai là HEAD, Q2 hoặc Q7 thì branch là phần đó; các tên còn lại (ví dụ 13_Campaigns Trung thu 2022) gán HEAD.",
   "why": "Tên chiến dịch theo mẫu <mã số>_<chi nhánh>_<dòng hoa>; ngân sách được tách theo chi nhánh.", "from_issue": ["QI-FB-11"],
   "rows_affected": st["CR-02_nonpattern_rows"], "rows_note": "số dòng gán HEAD do tên không theo mẫu", "metrics_affected": ["spent", "msgs", "cost_per_msg"], "status": "ai_inferred"},
  {"id": "CR-03", "table": "fb_ads_clean", "type": "map", "applied": True,
   "text": "Cột product_line (dòng hoa) lấy từ phần trước dấu gạch dưới đầu tiên của Campaign name: 01 Embrace of Tana, 03 Dreamy, 04 Breezy, 05 Thiết kế, 07 Hoa cắt cành, 08 Daily Flower, 10 Lan hồ điệp, 11 Hỗn hợp, 13 Chiến dịch dịp lễ, BR Xây dựng thương hiệu.",
   "why": "Mã số đầu tên chiến dịch ứng 1:1 với dòng sản phẩm; mã 13 gồm ba chiến dịch dịp lễ; ba chiến dịch BR là chiến dịch tương tác và tiếp cận chung.", "from_issue": ["QI-FB-11"],
   "rows_affected": st["CR-03"], "metrics_affected": ["spent", "msgs", "cost_per_msg"], "status": "ai_inferred"},
  {"id": "CR-04", "table": "fb_ads_clean", "type": "derive", "applied": True,
   "text": "Cột week là chữ Tuần cộng ngày thứ Hai đầu tuần của cột date dạng dd/mm, ví dụ Tuần 21/09 (tuần từ thứ Hai đến Chủ nhật).",
   "why": "Biểu đồ xu hướng theo tuần.", "from_issue": [], "rows_affected": st["CR-04"], "metrics_affected": [], "status": "ai_inferred"},
  {"id": "CR-05", "table": "fb_ads_clean", "type": "filter", "applied": True,
   "text": "Giữ mọi dòng có Impressions bằng 0 (quảng cáo không phân phối trong ngày), kể cả khi các dòng đó có Messaging lớn hơn 0; tin nhắn ở các dòng này được cộng vào số tin nhắn của ngày đó.",
   "why": str(st["CR-05"]) + " dòng không có lượt hiển thị vẫn ghi tin nhắn, có thể là tin nhắn ghi nhận trễ từ quảng cáo đã chạy hôm trước. Ads Manager cũng cộng số này vào kết quả.", "from_issue": ["QI-FB-08"],
   "rows_affected": st["CR-05"], "metrics_affected": ["msgs", "cost_per_msg", "msg_per_k"], "status": "approved", "approved_note": "Người dùng chọn Giữ trên thẻ quyết định ngày 06/12/2026",
   "decision_note": "Giữ (khuyến nghị, khớp Ads Manager): " + vn(MS) + " tin nhắn, chi phí mỗi tin nhắn " + vn(keep) + " đ. Bỏ " + str(st['CR-05_msgs']) + " tin nhắn ở dòng không hiển thị: " + vn(MS - st['CR-05_msgs']) + " tin nhắn, chi phí mỗi tin nhắn " + vn(drop) + " đ (cao hơn " + f"{drop/keep*100-100:.1f}".replace(".", ",") + "%)."},
  {"id": "CR-06", "table": "fb_ads_clean", "type": "derive", "applied": True,
   "text": "Cột impr_k bằng Impressions chia 1.000, dùng làm mẫu số của CPM và tin nhắn trên 1.000 lượt hiển thị.",
   "why": "CPM và tin nhắn trên 1.000 hiển thị tính trên nghìn lượt hiển thị.", "from_issue": ["QI-FB-06"], "rows_affected": st["CR-06"], "metrics_affected": ["cpm", "msg_per_k"], "status": "ai_inferred"},
  {"id": "CR-07", "table": "fb_ads_clean", "type": "map", "applied": True,
   "text": "Cột objective lấy từ Objective và đổi nhãn: Messages thành Tin nhắn, Engagement thành Tương tác, Reach thành Tiếp cận.",
   "why": "Nhãn tiếng Việt trên dashboard.", "from_issue": [], "rows_affected": st["CR-07"], "metrics_affected": [], "status": "ai_inferred"}
 ],
 "columns": {
  "fb_ads_clean.date": "Ngày báo cáo từ cột Reporting starts, yyyy-mm-dd",
  "fb_ads_clean.week": "Nhãn tuần: Tuần dd/mm của thứ Hai đầu tuần (luật CR-04)",
  "fb_ads_clean.branch": "Chi nhánh suy từ tên chiến dịch (luật CR-02)",
  "fb_ads_clean.product_line": "Dòng hoa suy từ mã số đầu tên chiến dịch (luật CR-03)",
  "fb_ads_clean.objective": "Mục tiêu chiến dịch, nhãn tiếng Việt (luật CR-07)",
  "fb_ads_clean.campaign": "Campaign name giữ nguyên",
  "fb_ads_clean.adset": "Ad Set Name giữ nguyên",
  "fb_ads_clean.spent": "Spent (VND), số nguyên",
  "fb_ads_clean.impressions": "Impressions",
  "fb_ads_clean.impr_k": "Impressions chia 1.000 (luật CR-06)",
  "fb_ads_clean.link_clicks": "Link clicks",
  "fb_ads_clean.messaging": "Messaging (số cuộc trò chuyện tin nhắn)"
 },
 "issue_resolutions": {
  "QI-FB-01": "Không cần khoá quảng cáo: mọi chỉ số trên dashboard là tổng cộng dồn theo dòng, không đếm số quảng cáo riêng biệt, nên Ad name trùng không làm lệch số. Dashboard xem tới mức nhóm quảng cáo, không xuống mức Ad name."
 }
}
json.dump(doc, open("02_cleaning_rules.json", "w"), ensure_ascii=False, indent=1)
print(doc["rules"][4]["decision_note"])

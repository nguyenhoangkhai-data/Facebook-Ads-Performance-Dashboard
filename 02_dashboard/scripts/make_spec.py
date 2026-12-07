import json
import pandas as pd
from datetime import date, timedelta
_D = pd.read_csv("../data_raw/fb_ads_clean.csv")
_L = date.fromisoformat(_D["date"].max()); _F = date.fromisoformat(_D["date"].min())
_N = _D["source_file"].nunique(); _ROWS = len(_D); _SP = int(_D["spent"].sum())
iso = lambda d: d.isoformat(); dm = lambda d: d.strftime("%d/%m"); dmy = lambda d: d.strftime("%d/%m/%Y")
vn = lambda x: f"{x:,}".replace(",", ".")
TEST_DAYS = ["2026-10-21"]  # file tạo giả để thử cập nhật dữ liệu, người dùng đồng ý đưa vào
_TEST = [d for d in TEST_DAYS if d <= iso(_L)]
TEST_NOTE = (". Ngày " + ", ".join(dm(date.fromisoformat(d)) for d in _TEST) + " là số liệu test") if _TEST else ""
RECO = json.load(open("reco_zone.json"))
M = lambda label, formula, calc: {"label": label, "formula": formula, "calc": calc}
B = lambda col: {"type": "base", "agg": "sum", "column": col, "table": "fb_ads_clean", "filters": []}
R = lambda n, d: {"type": "ratio", "num": n, "den": d}
metrics = {
 "spent": M("Tiền chi quảng cáo", "Tổng cột spent (Spent, VND) của bảng gộp, mọi dòng trong khoảng ngày và bộ lọc đang chọn", B("spent")),
 "impr": M("Lượt hiển thị", "Tổng cột impressions (Impressions) của mọi dòng trong khoảng ngày và bộ lọc đang chọn", B("impressions")),
 "impr_k": M("Nghìn lượt hiển thị", "Tổng cột impr_k (Impressions chia 1.000) trong khoảng ngày và bộ lọc đang chọn", B("impr_k")),
 "clicks": M("Link click", "Tổng cột link_clicks (Link clicks) trong khoảng ngày và bộ lọc đang chọn", B("link_clicks")),
 "msgs": M("Số tin nhắn", "Tổng cột messaging (Messaging) của mọi dòng, kể cả dòng không có lượt hiển thị, trong khoảng ngày và bộ lọc đang chọn", B("messaging")),
 "cost_per_msg": M("Chi phí mỗi tin nhắn", "Tiền chi chia Số tin nhắn, tổng chia tổng sau khi lọc; dưới 5 tin nhắn hiện mẫu nhỏ", R("spent", "msgs")),
 "cpm": M("CPM", "Tiền chi chia Nghìn lượt hiển thị, tổng chia tổng sau khi lọc; dưới 1.000 lượt hiển thị hiện mẫu nhỏ", R("spent", "impr_k")),
 "ctr": M("CTR", "Link click chia Lượt hiển thị, tổng chia tổng sau khi lọc; dưới 1.000 lượt hiển thị hiện mẫu nhỏ", R("clicks", "impr")),
 "cpc": M("Chi phí mỗi link click", "Tiền chi chia Link click, tổng chia tổng sau khi lọc; dưới 10 link click hiện mẫu nhỏ", R("spent", "clicks")),
 "spent_tn": M("Tiền chi chiến dịch Tin nhắn", "Tổng cột spent của các dòng có objective = Tin nhắn (Objective Messages), trong khoảng ngày và bộ lọc đang chọn", {**B("spent"), "filters": [{"column": "objective", "op": "==", "value": "Tin nhắn"}]}),
 "msgs_tn": M("Tin nhắn từ chiến dịch Tin nhắn", "Tổng cột messaging của các dòng có objective = Tin nhắn, trong khoảng ngày và bộ lọc đang chọn", {**B("messaging"), "filters": [{"column": "objective", "op": "==", "value": "Tin nhắn"}]}),
 "spent_tt": M("Tiền chi chiến dịch Tương tác", "Tổng cột spent của các dòng có objective = Tương tác (Objective Engagement), trong khoảng ngày và bộ lọc đang chọn", {**B("spent"), "filters": [{"column": "objective", "op": "==", "value": "Tương tác"}]}),
 "msgs_tt": M("Tin nhắn từ chiến dịch Tương tác", "Tổng cột messaging của các dòng có objective = Tương tác, trong khoảng ngày và bộ lọc đang chọn", {**B("messaging"), "filters": [{"column": "objective", "op": "==", "value": "Tương tác"}]}),
 "cost_per_msg_tn": M("Chi phí mỗi tin nhắn, chiến dịch Tin nhắn", "Tiền chi chiến dịch Tin nhắn chia Tin nhắn từ chiến dịch Tin nhắn, tổng chia tổng sau khi lọc; dưới 5 tin nhắn hiện mẫu nhỏ", R("spent_tn", "msgs_tn")),
 "cost_per_msg_tt": M("Chi phí mỗi tin nhắn, chiến dịch Tương tác", "Tiền chi chiến dịch Tương tác chia Tin nhắn từ chiến dịch Tương tác, tổng chia tổng sau khi lọc; dưới 5 tin nhắn hiện mẫu nhỏ", R("spent_tt", "msgs_tt")),
 "msg_per_k": M("Tin nhắn trên 1.000 lượt hiển thị", "Số tin nhắn chia Nghìn lượt hiển thị, tổng chia tổng sau khi lọc; dưới 1.000 lượt hiển thị hiện mẫu nhỏ", R("msgs", "impr_k")),
}
def kpi(id, measure, label, sub=None, hero=False, compare_mode="pct", flat=3, meaning="", short=None):
    z = {"id": id, "type": "kpi", "cube": "ads", "measure": measure, "label": label, "hero": hero,
         "compare": {"measure": measure, "period": "prev", "mode": compare_mode, "label": "so với kỳ trước", "flat": flat},
         "layer": "noteworthy", "short_name": short or label, "meaning": meaning}
    if sub: z["sub"] = sub
    return z
spec = {
 "prd": {
  "product_name": "Dashboard hiệu quả quảng cáo Facebook",
  "summary": "Dashboard giúp người quản lý ngân sách quảng cáo thấy tiền đang chảy vào chiến dịch, dòng hoa, chi nhánh nào và chỗ nào ra tin nhắn rẻ hay đắt, để dồn ngân sách tuần tới vào chỗ hiệu quả và tắt chỗ kém.",
  "audience": "Người chạy quảng cáo Facebook của shop, quản lý ngân sách hằng tuần",
  "usage": "Xem hằng tuần, khoảng 10 phút, trước khi chỉnh ngân sách cho tuần sau. Xem trên máy tính.",
  "dashboard_type": "Dashboard chiến thuật (tactical): đo tiến độ và phân tích đa chiều, có bộ lọc để đi sâu",
  "problem_type": "Bài toán tối ưu: giảm chi phí mỗi tin nhắn với cùng ngân sách",
  "decisions": ["Dồn hay cắt ngân sách giữa các chiến dịch, dòng hoa, chi nhánh", "Tắt hoặc làm mới nhóm quảng cáo có chi phí mỗi tin nhắn cao", "Biết tin nhắn đắt do giá hiển thị (CPM) hay do nội dung ít người nhắn"],
  "questions": ["Chi phí mỗi tin nhắn đang tốt lên hay xấu đi so với kỳ trước?", "Tiền đang dồn vào đâu, chỗ nào ra tin nhắn rẻ hay đắt?", "Tin nhắn đắt là do mua hiển thị đắt hay do quảng cáo ít người nhắn tin?"],
  "north_star": "cost_per_msg",
  "key_metrics": [
   {"measure": "cost_per_msg", "meaning": "Chỉ số chính (NorthStar). Trung bình tốn bao nhiêu tiền để có một tin nhắn.", "formula": "Tổng tiền chi chia tổng số tin nhắn"},
   {"measure": "spent", "meaning": "Đã tiêu bao nhiêu tiền quảng cáo.", "formula": "Tổng cột Spent"},
   {"measure": "msgs", "meaning": "Quảng cáo mang về bao nhiêu tin nhắn.", "formula": "Tổng cột Messaging"},
   {"measure": "cpm", "meaning": "Giá mua 1.000 lượt hiển thị.", "formula": "Tổng tiền chi chia tổng lượt hiển thị, nhân 1.000"},
   {"measure": "msg_per_k", "meaning": "Quảng cáo biến hiển thị thành tin nhắn tốt đến đâu.", "formula": "Tổng tin nhắn chia tổng lượt hiển thị, nhân 1.000. Chi phí mỗi tin nhắn = CPM chia chỉ số này"}
  ],
  "out_of_scope": ["Doanh thu, ROAS, chi phí mỗi đơn: cột Conversions và Conversion values bằng 0 ở mọi dòng", "Reach (số người tiếp cận): không cộng được qua ngày và quảng cáo", "Phân tích từng mẫu quảng cáo (Ad name): file không có mã quảng cáo riêng, cùng Ad name dùng cho nhiều quảng cáo", "Tin nhắn có thành đơn hay không: cần dữ liệu bán hàng"],
  "open_questions": [
   "Cách tách chi nhánh và dòng hoa từ tên chiến dịch đã đúng chưa (đặc biệt nhóm BR và mã 13)?",
   "Ba ngày Chủ nhật 27/09, 04/10, 18/10 ít dòng hơn hẳn: do tắt quảng cáo hay xuất file thiếu?"
  ],
  "visual_rules": [
   {"title": "Số tiền không kèm chữ đ.", "rule": "Giá trị tiền hiện số trần (KPI, nhãn thanh, ô bảng, tiêu đề, trang đề xuất), không có chữ \"đ\" phía sau và tên chỉ số không kèm \"(đ)\". Đơn vị tiền ghi một lần dưới tên dashboard: \"Đơn vị tiền: đồng\".", "where": "toàn bộ dashboard", "example": "Thẻ KPI ghi \"23.427\"; tiêu đề ghi \"CPM cao nhất 77.914\"; tiền chi ghi \"56,5M\"."},
   {"title": "Biểu đồ thanh: thanh thường nhạt, điểm nóng đậm.", "rule": "Chỉ tô đậm nhóm cần chú ý, các thanh còn lại màu xám nhạt, giống quy ước trang Tổng quan.", "where": "Tiền chi theo chi nhánh (tô chi nhánh tiêu nhiều nhất); So hiệu quả theo nhóm (CPM, chi phí link click từ 1,3 lần mức chung; tỷ lệ nhắn tin, CTR là 2 nhóm thấp nhất)", "example": "Xem CPM theo dòng hoa: Hoa cắt cành 77.914, gấp khoảng 1,4 lần mức chung 55.413, nên được tô đậm."},
   {"title": "Bảng tô màu ô theo mức chung.", "rule": "So từng ô với dòng tổng của chính bộ lọc đang chọn, theo hướng tốt của chỉ số: đỏ đậm là kém hơn từ 50%, đỏ nhạt là kém hơn từ 15%, xanh là tốt hơn từ 15%. Ô mẫu nhỏ không tô. Dưới bảng có chú giải màu.", "where": "Bảng chiến dịch (chi phí mỗi tin nhắn, CTR, CPM); Bảng nhóm quảng cáo (chi phí mỗi tin nhắn, CPM, tin nhắn trên 1.000 lượt hiển thị, CTR)", "example": "Cả kỳ dữ liệu, chiến dịch Trung thu 2022 tốn 66.523 mỗi tin nhắn, gấp 2,8 lần mức chung 23.427, nên ô này đỏ đậm."},
   {"title": "Dòng tiêu tiền mà không có tin nhắn nào được đánh dấu.", "rule": "Dòng có tiền chi lớn hơn 0 và 0 tin nhắn: in đậm, vạch đỏ bên trái, gắn nhãn \"0 tin nhắn\".", "where": "Bảng chiến dịch, Bảng nhóm quảng cáo", "example": "Chiến dịch 13_HEAD_Campaign tiêu 28.537 ngày 17/10 mà 0 tin nhắn."},
   {"title": "Mũi tên so với kỳ trước ngay trong ô.", "rule": "Ô chi phí mỗi tin nhắn của bảng chiến dịch có thêm mũi tên và phần trăm so với kỳ trước (đỏ là xấu đi, xanh là tốt lên). Khi khoảng ngày không có kỳ trước, tiêu đề cột ghi \"(chưa có)\" và ô để trống thay vì lặp chữ ở mọi dòng.", "where": "Bảng chiến dịch", "example": "\"25.100 ▲8%\" nghĩa là đắt hơn kỳ trước 8%."},
   {"title": "Bảng dễ đọc hơn.", "rule": "Hàng tiêu đề nền xám, dòng xen kẽ màu nhạt, thanh trong ô tiền chi đậm hơn để so độ lớn bằng mắt.", "where": "Mọi bảng"},
   {"title": "Trục và nhãn gọn.", "rule": "Trục ngày luôn có nhãn ngày cuối, các nhãn cách đều và không dính nhau; trục số rút gọn \"20K\" thay vì \"20,0K\"; nhãn dài trên biểu đồ thanh ngang xuống hai dòng, không bị cắt.", "where": "Mọi biểu đồ"}
  ],
  "data_notes": [f"Nguồn: {_N} file báo cáo ngày FB_Ads_Report, {dm(_F)} đến {dmy(_L)}, {vn(_ROWS)} dòng, tổng tiền chi {vn(_SP)} đ{TEST_NOTE}.", "Không dùng các cột tỷ lệ có sẵn (CTR, CPM, CPC) vì là tỷ lệ từng dòng; mọi tỷ lệ tính lại bằng tổng chia tổng.", "Chi phí mỗi link click tự tính, khác cột CPC (All) của Facebook (chia cho mọi loại click)."]
 },
 "title": "Hiệu quả quảng cáo Facebook",
 "subtitle": f"Báo cáo ngày từ Ads Manager, gộp {_N} file. Đơn vị tiền: đồng{TEST_NOTE}",
 "as_of_label": f"Dữ liệu tới {dmy(_L)}",
 "scope_all": "Toàn tài khoản",
 "default_cube": "ads",
 "lang_allow": ["Embrace", "of", "Tana", "Daily", "Flower", "Breezy", "Dreamy", "HEAD", "BR", "Retageting", "HTM", "Mokar", "Test", "Lookalike"],
 "filters": [
  {"dim": "date", "type": "date_range", "label": "Ngày", "default": {"from": iso(_L - timedelta(13)), "to": iso(_L)},
   "presets": [{"label": "14 ngày gần nhất", "from": iso(_L - timedelta(13)), "to": iso(_L)}, {"label": "7 ngày gần nhất", "from": iso(_L - timedelta(6)), "to": iso(_L)}, {"label": f"Tháng {_L.month}/{_L.year}", "from": iso(_L.replace(day=1)), "to": iso(_L)}],
   "why": "Xem hằng tuần, so với kỳ liền trước cùng độ dài"},
  {"dim": "branch", "why": "Ngân sách tách theo chi nhánh"},
  {"dim": "product_line", "why": "Quyết định dồn tiền cho dòng hoa nào"},
  {"dim": "objective", "why": "Chiến dịch Tin nhắn và Tương tác có mục tiêu khác nhau, cần xem riêng để so công bằng"}
 ],
 "metrics": metrics,
 "pages": [
  {"id": "summary", "nav": "Tổng quan", "question": "Chi phí mỗi tin nhắn đang tốt lên hay xấu đi so với kỳ trước?",
   "title": "Chi phí mỗi tin nhắn {chg.cost_per_msg} so với kỳ trước, ở mức {m.cost_per_msg}: tin nhắn {chg.msgs}, tiền chi {chg.spent}",
   "title_fallback": ["Mỗi tin nhắn tốn {m.cost_per_msg}: tiền chi {m.spent}, mang về {m.msgs} tin nhắn", "Phạm vi đang lọc có dưới 5 tin nhắn, chưa đủ để đọc chi phí mỗi tin nhắn: xem tiền chi và số tin nhắn"],
   "layout": [["k_cpmsg", "k_spent", "k_msgs"], ["t_spent", "t_msgs", "t_cpmsg"], ["by_line"]],
   "zones": [
    kpi("k_cpmsg", "cost_per_msg", "Chi phí mỗi tin nhắn", sub="{m.spent} tiền chi trên {m.msgs} tin nhắn", hero=True, meaning="Trả lời ngay: mỗi tin nhắn đang đắt lên hay rẻ đi."),
    kpi("k_spent", "spent", "Tiền chi quảng cáo", meaning="Cho biết đã tiêu nhiều hơn hay ít hơn kỳ trước."),
    kpi("k_msgs", "msgs", "Số tin nhắn", meaning="Cho biết kết quả mang về nhiều hơn hay ít hơn kỳ trước."),
    {"id": "t_spent", "type": "line", "cube": "ads", "x": "date", "measures": ["spent"], "date_mode": "context", "maxTicks": 6,
     "title": "Cả kỳ dữ liệu: tiền chi cao nhất {max_value} ngày {max_label}, thấp nhất {min_value} ngày {min_label}",
     "title_fallback": "Tiền chi theo ngày trong toàn bộ dữ liệu",
     "subtitle": "Đường hiện đủ mọi ngày; vùng tô là khoảng ngày đang chọn",
     "layer": "important", "short_name": "Tiền chi theo ngày", "meaning": "Thấy ngân sách mỗi ngày đang tăng hay giảm và ngày nào tiêu bất thường."},
    {"id": "t_msgs", "type": "line", "cube": "ads", "x": "date", "measures": ["msgs"], "date_mode": "context", "maxTicks": 6, "colors": ["accent2"],
     "title": "Cả kỳ dữ liệu: tin nhắn nhiều nhất {max_value} ngày {max_label}, ít nhất {min_value} ngày {min_label}",
     "title_fallback": "Số tin nhắn theo ngày trong toàn bộ dữ liệu",
     "subtitle": "Đường hiện đủ mọi ngày; vùng tô là khoảng ngày đang chọn",
     "layer": "important", "short_name": "Số tin nhắn theo ngày", "meaning": "Thấy kết quả mỗi ngày có đi cùng chiều với tiền chi không."},
    {"id": "t_cpmsg", "type": "line", "cube": "ads", "x": "date", "measures": ["cost_per_msg_tn", "cost_per_msg_tt"], "token_measure": "cost_per_msg_tt", "colors": ["primary", "accent2"], "date_mode": "context", "maxTicks": 6,
     "title": "Cả kỳ dữ liệu ({scope}). Chiến dịch Tương tác tiêu {m.spent_tt}, mỗi tin nhắn tốn {m.cost_per_msg_tt}, so với {m.cost_per_msg_tn} ở chiến dịch Tin nhắn",
     "title_fallback": ["Chi phí mỗi tin nhắn theo ngày, tách chiến dịch Tin nhắn và Tương tác", "Chi phí mỗi tin nhắn theo ngày, tách chiến dịch Tin nhắn và Tương tác"],
     "subtitle": "Tiền chi trong ngày chia tin nhắn trong ngày, theo mục tiêu chiến dịch",
     "footnote": "Chiến dịch Tương tác không nhắm tin nhắn nên mỗi tin nhắn đắt hơn là bình thường; câu hỏi là có đáng dành phần ngân sách đó không. Đường đứt ở ngày nhóm đó có dưới 5 tin nhắn",
     "layer": "important", "short_name": "Chi phí mỗi tin nhắn theo ngày, 2 mục tiêu", "meaning": "Thấy chiến dịch Tin nhắn và Tương tác đang đắt lên hay rẻ đi, và có đi ngược chiều nhau không."},
    {"id": "by_line", "type": "hbar", "cube": "ads", "groupBy": "product_line", "measure": "cost_per_msg_tn", "label_measure": "msgs_tn", "sort": "desc", "refLine": True, "refLabel": "Chung",
     "highlight": {"type": "threshold", "gte_multiple": 1.5, "min": {"measure": "msgs_tn", "gte": 20}, "measures": ["cost_per_msg_tn"]},
     "title": "Chỉ so chiến dịch Tin nhắn: {top_all} đắt nhất {top_value} mỗi tin nhắn, bằng {top_multiple} mức chung",
     "title_fallback": "Phạm vi đang lọc không có dòng hoa nào chạy chiến dịch Tin nhắn đủ 5 tin nhắn để so",
     "title_selected": "{selected}: chi phí mỗi tin nhắn (chiến dịch Tin nhắn) {selected_value}, xếp {selected_rank}/{n_valid} dòng hoa",
     "subtitle": "Chỉ tính chiến dịch mục tiêu Tin nhắn để so công bằng. Bấm vào thanh để lọc toàn báo cáo",
     "footnote": "Tô đậm: từ 1,5 lần mức chung và từ 20 tin nhắn. Xem chi tiết từng chiến dịch ở trang Phân bổ ngân sách",
     "layer": "important", "short_name": "Chi phí mỗi tin nhắn theo dòng hoa", "meaning": "So công bằng các dòng hoa chạy cùng mục tiêu Tin nhắn để biết nên dồn tiền cho dòng nào."}
   ]},
  {"id": "allocation", "nav": "Phân bổ ngân sách", "question": "Tiền đang dồn vào đâu, chỗ nào ra tin nhắn rẻ hay đắt?",
   "title": "Chi nhánh {top.branch.spent} tiêu nhiều nhất {topv.branch.spent}; chiến dịch tốn tiền nhất là {top.campaign.spent} ({topv.campaign.spent}), mỗi tin nhắn chung {m.cost_per_msg}",
   "title_fallback": "{range}: tiền chi {m.spent}, mang về {m.msgs} tin nhắn",
   "layout": [["explorer", "share"], ["camp_table"]],
   "zones": [
    {"id": "explorer", "type": "hbar", "cube": "ads", "groupBy": "campaign", "measure": "cost_per_msg", "label_measure": "msgs", "sort": "desc", "refLine": True, "refLabel": "Chung",
     "field_parameter": {"dimensions": ["campaign", "product_line", "branch", "objective"], "measures": ["cost_per_msg", "spent", "msgs", "ctr"]},
     "highlight": {"type": "threshold", "gte_multiple": 1.5, "min": {"measure": "msgs", "gte": 20}, "measures": ["cost_per_msg"]},
     "title": "{top_all} cao nhất theo {measure}: {top_value}, bằng {top_multiple} mức chung",
     "token_min": {"measure": "msgs", "gte": 20, "measures": ["cost_per_msg"]},
     "title_by_measure": {"cost_per_msg": "Trong các nhóm từ 20 tin nhắn, {top_all} đắt nhất: {top_value} mỗi tin nhắn, bằng {top_multiple} mức chung", "ctr": "{top_all} có CTR cao nhất {top_value}, bằng {top_multiple} mức chung", "spent": "{top} tiêu nhiều tiền nhất {top_value}, chiếm {top_share} tiền chi", "msgs": "{top} mang về nhiều tin nhắn nhất {top_value}, chiếm {top_share} số tin nhắn"},
     "title_fallback": "Chưa nhóm nào đủ quy mô để so {measure} trong phạm vi đang lọc",
     "title_selected": "{selected}: {measure} {selected_value}, xếp {selected_rank}/{n_valid} theo {dim}",
     "subtitle": "Đổi chiều và chỉ số ở góc phải. Bấm vào thanh để lọc toàn báo cáo",
     "footnote": "Số trong ngoặc là số tin nhắn. Khi xem chi phí mỗi tin nhắn: tô đậm nhóm từ 1,5 lần mức chung và từ 20 tin nhắn; dưới 5 tin nhắn hiện mẫu nhỏ",
     "layer": "important", "short_name": "Biểu đồ tìm chỗ đắt và chỗ tốn tiền", "meaning": "Tự đổi chiều (chiến dịch, dòng hoa, chi nhánh, mục tiêu) và chỉ số để tìm chỗ nên cắt hoặc dồn tiền."},
    {"id": "share", "type": "hbar", "cube": "ads", "groupBy": "branch", "measure": "spent", "label_measure": "msgs", "sort": "desc", "highlight": {"type": "top", "n": 1}, "footnote": "Số trong ngoặc là số tin nhắn. Tô đậm chi nhánh tiêu nhiều tiền nhất",
     "title": "{top} tiêu nhiều nhất {top_value}, chiếm {top_share} tiền chi",
     "title_fallback": "Không có tiền chi trong phạm vi đang lọc",
     "title_selected": "{selected}: tiền chi {selected_value}, xếp {selected_rank}/{n_valid} chi nhánh",
     "subtitle": "Bấm vào thanh để lọc toàn báo cáo",
     "layer": "important", "short_name": "Tiền chi theo chi nhánh", "meaning": "Thấy ngân sách đang dồn vào chi nhánh nào trước khi so hiệu quả."},
    {"id": "camp_table", "type": "table", "cube": "ads", "groupBy": "campaign", "columns": ["spent", "msgs", "cost_per_msg", "cost_per_msg@prev", "ctr", "cpm"], "sortBy": "spent", "barColumn": "spent", "total": True,
     "heat": {"measures": ["cost_per_msg", "ctr", "cpm"], "mild": 1.15, "strong": 1.5}, "zero_flag": {"measure": "msgs", "when": "spent", "text": "0 tin nhắn"},
     "title": "Chi tiết theo chiến dịch", "subtitle": "Sắp theo tiền chi. Màu ô so với dòng tổng; mũi tên so chi phí mỗi tin nhắn với kỳ trước cùng số ngày; mẫu nhỏ là dưới 5 tin nhắn",
     "layer": "tertiary", "short_name": "Bảng chiến dịch", "meaning": "Tra số từng chiến dịch và so chi phí mỗi tin nhắn với kỳ trước trước khi chỉnh ngân sách."}
   ]},
  {"id": "efficiency", "nav": "Hiệu quả quảng cáo", "question": "Tin nhắn đắt là do mua hiển thị đắt hay do quảng cáo ít người nhắn tin?",
   "title": "So với kỳ trước, giá hiển thị (CPM) {chg.cpm} còn tỷ lệ nhắn tin {chg.msg_per_k}, nên chi phí mỗi tin nhắn {chg.cost_per_msg}",
   "title_fallback": ["CPM {m.cpm}, tỷ lệ nhắn tin {m.msg_per_k} tin trên 1.000 lượt hiển thị", "Phạm vi đang lọc có dưới 1.000 lượt hiển thị, chưa đủ để đọc CPM và tỷ lệ nhắn tin"],
   "layout": [["k_cpm2", "k_mpk", "k_ctr", "k_cpc"], ["eff_line", "eff_bar"], ["adset_table"]],
   "zones": [
    kpi("k_cpm2", "cpm", "CPM (giá 1.000 lượt hiển thị)", short="CPM", meaning="Giá mua hiển thị tăng thì tin nhắn đắt lên dù nội dung không đổi."),
    kpi("k_mpk", "msg_per_k", "Tin nhắn trên 1.000 lượt hiển thị", hero=True, sub="Chi phí mỗi tin nhắn = CPM chia chỉ số này", meaning="Đo nội dung quảng cáo kéo được người nhắn tin tốt đến đâu."),
    kpi("k_ctr", "ctr", "CTR (tỷ lệ bấm link)", short="CTR", compare_mode="pp", flat=0.05, meaning="Cho biết quảng cáo có hấp dẫn để người xem bấm vào không."),
    kpi("k_cpc", "cpc", "Chi phí mỗi link click", meaning="Giá của một lượt bấm link, dùng so với chi phí mỗi tin nhắn."),
    {"id": "eff_line", "type": "line", "cube": "ads", "x": "date", "measures": ["cpm"], "date_mode": "context",
     "field_parameter": {"measures": ["cpm", "msg_per_k", "ctr", "cost_per_msg"]},
     "title": "Cả kỳ dữ liệu, {measure} cao nhất {max_value} ngày {max_label}, thấp nhất {min_value} ngày {min_label}",
     "title_fallback": "{measure} theo ngày trong toàn bộ dữ liệu",
     "subtitle": "Đổi chỉ số ở góc phải. Vùng tô là khoảng ngày đang chọn",
     "layer": "important", "short_name": "Xu hướng CPM và tỷ lệ nhắn tin", "meaning": "Thấy giá hiển thị hay tỷ lệ nhắn tin thay đổi trước, để biết nên sửa giá thầu hay sửa nội dung."},
    {"id": "eff_bar", "type": "hbar", "cube": "ads", "groupBy": "product_line", "measure": "cpm", "label_measure": "impr", "sort": "desc", "refLine": True, "refLabel": "Chung",
     "highlight": {"type": "threshold", "gte_multiple": 1.3, "by_measure": {"cpm": {"type": "threshold", "gte_multiple": 1.3}, "cpc": {"type": "threshold", "gte_multiple": 1.3}, "msg_per_k": {"type": "bottom", "n": 2}, "ctr": {"type": "bottom", "n": 2}}},
     "field_parameter": {"dimensions": ["product_line", "campaign", "branch"], "measures": ["cpm", "msg_per_k", "ctr", "cpc"]},
     "title": "{top_all} có {measure} cao nhất {top_value}, bằng {top_multiple} mức chung",
     "title_fallback": "Chưa nhóm nào đủ 1.000 lượt hiển thị để so {measure} trong phạm vi đang lọc",
     "title_selected": "{selected}: {measure} {selected_value}, xếp {selected_rank}/{n_valid} theo {dim}",
     "subtitle": "Đổi chiều và chỉ số ở góc phải. Bấm vào thanh để lọc toàn báo cáo",
     "footnote": "Số trong ngoặc là lượt hiển thị. Tô đậm nhóm kém: CPM và chi phí link click từ 1,3 lần mức chung; tỷ lệ nhắn tin và CTR là 2 nhóm thấp nhất. Dưới 1.000 lượt hiển thị hiện mẫu nhỏ",
     "layer": "important", "short_name": "So hiệu quả theo nhóm", "meaning": "Tìm nhóm có giá hiển thị đắt hoặc nội dung ít người nhắn để sửa đúng chỗ."},
    {"id": "adset_table", "type": "table", "cube": "ads", "groupBy": "adset", "columns": ["spent", "msgs", "cost_per_msg", "cpm", "msg_per_k", "ctr"], "sortBy": "spent", "barColumn": "spent", "topN": 15, "total": True,
     "heat": {"measures": ["cost_per_msg", "cpm", "msg_per_k", "ctr"], "mild": 1.15, "strong": 1.5}, "zero_flag": {"measure": "msgs", "when": "spent", "text": "0 tin nhắn"},
     "title": "15 nhóm quảng cáo tiêu nhiều tiền nhất", "subtitle": "Màu ô so với dòng tổng, tính trên mọi nhóm quảng cáo trong phạm vi đang lọc",
     "layer": "tertiary", "short_name": "Bảng nhóm quảng cáo", "meaning": "Chọn nhóm quảng cáo cụ thể để tắt, giảm hoặc tăng ngân sách."}
   ]},
  {"id": "recommendation", "nav": "Nhận định và đề xuất", "filters_disabled": True, "scope_note": f"Dựa trên số liệu toàn tài khoản, {dm(_F)} đến {dmy(_L)}{TEST_NOTE}.",
   "question": "Tuần tới nên làm gì với ngân sách?", "title": "Dồn tiền về chiến dịch Tin nhắn: mỗi tin nhắn ở đó tốn {m.cost_per_msg_tn}, so với {m.cost_per_msg_tt} ở chiến dịch Tương tác", "title_fallback": "Nhận định và đề xuất cho tuần tới",
   "layout": [["reco"]],
   "zones": [RECO]}
 ]
}
json.dump(spec, open("03_dashboard_spec.json", "w"), ensure_ascii=False, indent=1)

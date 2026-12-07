## Data Profile: fb_ads (gộp 29 file FB_Ads_Report_YYYY-MM-DD.xlsx, sheet Data)

Mọi số dưới đây tính bằng `work/02_explore/fb_ads_profile.py` (pandas + openpyxl, chạy `python3 -I`), kết quả máy đọc ở `fb_ads_profile_out.json`. Ad name đọc bằng openpyxl giữ kiểu chuỗi (mọi ô Ad name trong file đều là kiểu chuỗi).

### Overview
- Bảng: 1 bảng gộp từ 29 file (thêm cột `source_file`), mỗi file đúng 1 sheet `Data`, cùng tiêu đề 21 cột, không có dòng trống, không có công thức.
- Rows: 1273 (24 đến 58 dòng/file, trung vị khoảng 44).
- Columns: 21 gốc + source_file: 4 chiều/định danh (Campaign name, Ad Set Name, Ad name, Objective), 1 thời gian, 14 chỉ số (8 số đếm, 6 tỷ lệ/chi phí đơn vị), 2 cột trống (col1, col2).
- Date range: 2026-09-22 đến 2026-10-20, đủ 29 ngày liên tục. `Reporting starts` khớp ngày trong tên file ở 29/29 file (mỗi file chỉ 1 ngày, giờ 00:00, múi giờ tài khoản, file không ghi múi giờ).
- Quy mô: 17 campaign, 101 ad set, 104 giá trị Ad name, 227 tổ hợp (campaign, ad set, Ad name). Tổng Spent 56,482,442 VND; Impressions 1,019,297; Link clicks 9,321; Messaging 2,411; Post comments 592.

### Grain và khoá
- Grain thật: **một dòng là một quảng cáo trong một ngày**, nhưng file không có Ad ID. Cột `Ad name` là chuỗi số 15 đến 16 chữ số, thực chất là ID bài viết/creative được dùng lại cho nhiều quảng cáo.
- Khoá (Reporting starts, Ad name): **không duy nhất**, trùng 711/1273 dòng trong 262 nhóm. 43 Ad name xuất hiện ở nhiều ad set (981 dòng), 12 Ad name ở nhiều campaign (500 dòng), 5 Ad name mang nhiều Objective (ví dụ 1216060202642821 nằm ở 4 campaign với Engagement, Messages, Reach).
- Khoá (ngày, Campaign name, Ad Set Name, Ad name): vẫn trùng 18 dòng trong 9 nhóm, số liệu khác nhau, nên là hai quảng cáo khác nhau cùng bài viết trong cùng ad set. Không có dòng trùng toàn bộ.
- Campaign sang Objective: 1:1 (mỗi campaign một Objective). Ad set sang campaign: 100/101 là 1:1, riêng `Retageting HTM` thuộc 3 campaign.
- Mỗi Ad name xuất hiện 1 đến 29 ngày (trung vị 5); 104/227 tổ hợp có ngày vắng giữa chừng (tắt rồi bật lại).

### Column Details

**Định danh và chiều**

| Cột | Vai trò | Null | Distinct | Ghi chú |
|---|---|---|---|---|
| source_file | identifier | 0 | 29 | thêm khi gộp |
| Campaign name | dimension | 0 | 17 | nhiều dòng nhất: 07_HEAD_Hoa cat canh 220, 10_HEAD_Lan Ho diep 201, 05_HEAD_Thiet ke 175; ít nhất: 03_HEAD_Dreamy 3, BR_HTM_Tiep can 3, 13_HEAD_Campaign 5 |
| Ad Set Name | dimension | 0 | 101 | nhiều nhất: HCC - Ghim quận 54, Test hoa bó tốt nghiệp 52, HCC-Doanh nhân 47; nhiều tên Test/Bản sao |
| Ad name | identifier | 0 | 104 | 1196 dòng chuỗi 15 đến 16 chữ số; 67 dòng (10 giá trị) dạng khoa học đã mất chính xác (3.2959E+15...); 10 dòng chữ (Breezy, Pre-Order chạy ẩn) |
| Objective | dimension | 0 | 3 | Messages 821, Engagement 449, Reach 3 |
| Reporting starts | temporal | 0 | 29 | datetime, 00:00 |

**Chỉ số đếm** (không âm ở mọi cột, không null)

| Cột | Min | Trung vị | Mean | p99 | Max | Số 0 | Tổng |
|---|---|---|---|---|---|---|---|
| Reach | 0 | 457 | 698.9 | 4811 | 11716 | 64 | 889682 (cộng có trùng người) |
| Impressions | 0 | 510 | 800.7 | 5348 | 12508 | 64 | 1019297 |
| Spent (VND, nguyên) | 0 | 29587 | 44370 | 214258 | 305989 | 64 | 56482442 |
| Link clicks | 0 | 3 | 7.3 | 99 | 186 | 299 | 9321 |
| Post comments | 0 | 0 | 0.47 | 7 | 18 | 999 | 592 |
| Messaging | 0 | 1 | 1.89 | 19 | 34 | 539 | 2411 |
| Conversions | 0 | 0 | 0 | 0 | 0 | 1273 | 0 |
| Conversion values | 0 | 0 | 0 | 0 | 0 | 1273 | 0 |
| col1, col2 | trống 100% | | | | | | |

Phân phối lệch phải (power law): một quảng cáo (Ad name 443021894376937) chiếm 5 giá trị Spent, Impressions, Reach lớn nhất. Tương quan Reach và Impressions 0.996; Spent với Messaging 0.77.

**Cột tỷ lệ: tính lại từ cột gốc** (so với dung sai tương đối 0.1%)

| Cột | Công thức kiểm | Kết quả | Khi mẫu số = 0 |
|---|---|---|---|
| Frequency | Impressions / Reach | khớp 1209/1209 | ghi 0 (64 dòng) |
| CTR (link click-through rate) | Link clicks / Impressions * 100 | khớp 1209/1209 | ghi 0 (64 dòng) |
| CPM (VND) | Spent / Impressions * 1000 | khớp 1209/1209 | ghi 0 (64 dòng) |
| Cost per 1,000 people reached | Spent / Reach * 1000 | khớp 1209/1209 | ghi 0 (64 dòng) |
| CPC (All) (VND) | Spent / Link clicks | **không khớp 974/974** | 32 dòng Spent>0 có CPC=0 |
| CPC (All) (VND) | Spent / Clicks (all), cột không có trong file | Spent/CPC ra số nguyên ở 1177/1177 dòng; trung vị gấp 11.1 lần Link clicks; tổng click (all) suy ra 84816 | |
| Cost per conversion | Spent / Conversions | không kiểm được, Conversions toàn 0 | ghi 0 |

Kết luận: 4 tỷ lệ tính lại được chính xác; CPC (All) dùng mẫu số Clicks (all) không xuất ra nên không tính lại từ cột có sẵn, chỉ suy ngược được Clicks (all) = round(Spent / CPC). Trung bình cộng cột tỷ lệ lệch tỷ lệ trên tổng: CTR trung bình dòng 0.751% so với 0.914% từ tổng; CPM 70613 so với 55413 VND.

**Thời gian và theo ngày**
- Không thiếu ngày. Spent theo ngày 1.30 đến 2.97 triệu VND, tăng dần về cuối kỳ (19 và 20/10 cao nhất 2.74 và 2.97 triệu).
- Chủ nhật ít dòng: 27/9 (24 dòng), 4/10 (24), 18/10 (25), riêng 11/10 có 38. Spent Chủ nhật 1.30, 1.31, 1.61, 1.95 triệu so với trung vị ngày khác 1.96 triệu.

### Kiểm tra đạt
- Tiêu đề 21 cột giống nhau ở 29 file; không dòng trống; không công thức; không có giá trị âm; Spent là số nguyên.
- Reach <= Impressions và Link clicks <= Impressions ở mọi dòng; không có dòng Spent>0 mà Impressions=0 hay ngược lại; không có Frequency <1 khi >0, không có CTR >100.
- Không có chuỗi giữ chỗ (N/A, TBD, xxx, 999999) trong Campaign name, Ad name, Objective; không có khoảng trắng đầu/cuối.

### Data Quality Issues

Tổng 14 vấn đề: 5 high, 5 medium, 4 low. Chi tiết và bằng chứng trong `fb_ads.json`.

**High**
1. **QI-FB-01 Ad name không phải khoá quảng cáo.** (ngày, Ad name) trùng 711 dòng/262 nhóm; Ad name là ID bài viết dùng lại ở nhiều ad set (43 giá trị, 981 dòng) và nhiều campaign (12 giá trị, 500 dòng). Đếm số quảng cáo bằng distinct Ad name hay nối bảng bằng Ad name sẽ sai. Đề xuất: khoá làm việc (ngày, campaign, ad set, Ad name), Objective lấy theo campaign.
2. **QI-FB-04 CPC (All) dùng mẫu số Clicks (all) không có trong file.** Không khớp Spent/Link clicks ở 974/974 dòng; click (all) ngầm định gấp khoảng 11 lần link click. Đề xuất: tự tính CPC link = sum(Spent)/sum(Link clicks); không dán nhãn CPC (All) là chi phí mỗi link click.
3. **QI-FB-05 Conversions, Conversion values, Cost per conversion toàn 0** ở 1273/1273 dòng. Không tính được CPA, ROAS. Kết quả thật là Messaging (2411) và Post comments (592).
4. **QI-FB-06 Cột tỷ lệ là tỷ lệ theo dòng, ghi 0 khi mẫu số 0** (64 dòng, thêm 32 dòng CPC=0 khi có chi tiêu). Lấy trung bình cột làm sai số (CTR 0.751% so với 0.914%, CPM 70613 so với 55413). Đề xuất: luôn tính lại từ tổng cột gốc.
5. **QI-FB-07 Reach không cộng được** qua ngày hay quảng cáo; tổng 889682 chỉ là cận trên; Frequency và chi phí mỗi 1000 người ở mức tổng hợp không tính đúng từ file ngày.

**Medium**
6. QI-FB-02 Khoá 4 cột vẫn trùng 18 dòng/9 nhóm (số liệu khác nhau, Spent 505696): không khử trùng, cộng gộp.
7. QI-FB-03 67 dòng Ad name dạng khoa học (10 giá trị) đã mất chính xác ngay trong file nguồn, ví dụ 1.21074E+15 dính 6 ad set; 10 dòng Ad name là chữ. Chiếm 3.16% Spent (dạng khoa học). Không khôi phục được, trừ 1.2048E+15 có đúng một ứng viên 1204820920433416.
8. QI-FB-08 64 dòng không phân phối (Impressions=0, Spent=0); 57 dòng trong đó có Messaging>0 (62 tin nhắn ghi nhận trễ), 7 dòng toàn 0. Giữ để không mất tin nhắn, loại khỏi đếm quảng cáo đang chạy.
9. QI-FB-09 Chủ nhật 27/9, 4/10, 18/10 chỉ 24 đến 25 dòng; 7, 7, 2 tổ hợp chạy Thứ 7 và Thứ 2 nhưng vắng Chủ nhật. Lịch chạy hay xuất thiếu: cần hỏi.
10. QI-FB-11 Tiền tố campaign gom nhóm được cho 13/17 tên (95.4% Spent): `<số>_<HEAD|Q2|Q7>_<dòng sản phẩm>`, số map 1:1 với dòng sản phẩm (01 Embrace of Tana, 03 Dreamy, 04 Breezy, 05 Thiet ke, 07 Hoa cat canh, 08 Daily Flower, 10 Lan Ho diep, 11 Hon hop), phần giữa là HEAD/Q2/Q7. Ngoại lệ: số 13 dùng cho 3 tên (một tên không theo mẫu: 13_Campaigns Trung thu 2022), 3 campaign BR_ (4.6% Spent) theo mẫu BR_<thương hiệu>_<mục tiêu>. Cần bảng map 17 dòng khai tay.

**Low**
11. QI-FB-10 Ad set tên Test/Bản sao/BS: 342 dòng, 25.2% Spent. Là chi tiêu thật, không phải dữ liệu chạy thử giả; không lọc.
12. QI-FB-12 Ad set Retageting HTM thuộc 3 campaign; luôn nhóm ad set kèm campaign.
13. QI-FB-13 Tên ad set gần trùng chỉ khác hoa thường (DS Hoa Test 12.6 / DS hoa Test 12.6; Sen Vu Lan / Sen Vu lan), khoảng trắng kép, chính tả Retageting. Không gộp tự động.
14. QI-FB-14 col1, col2 trống 100%: bỏ.

### Relationships and Patterns
- Phân cấp: dòng sản phẩm (tiền tố số) > chi nhánh (HEAD/Q2/Q7) > campaign > ad set > Ad name (bài viết) > quảng cáo (không có ID).
- Objective theo campaign: Messages ở 01, 04, 05, 08, 10, 11, 13_HEAD_Campaign_08.03; Engagement ở 03, 07 (cả HEAD/Q2/Q7), 13_Campaigns Trung thu 2022, 13_HEAD_Campaign, BR_HTM_Tuong tac, BR_Mokar_Tuong tac; Reach ở BR_HTM_Tiep can. 244 dòng Engagement vẫn có Messaging>0.
- Cột dẫn xuất: Frequency, CTR, CPM, Cost per 1000 reached, CPC (All), Cost per conversion đều là tỷ lệ theo dòng, không cộng được.
- Không có khoá nối sang bảng khác ngoài Ad name (ID bài viết) và tên campaign.

### Recommended Explorations
1. Xu hướng Spent, Messaging và chi phí mỗi tin nhắn theo ngày, nhóm theo dòng sản phẩm (tiền tố campaign), sau khi người dùng duyệt bảng map campaign.
2. So sánh Messages và Engagement: chi phí mỗi tin nhắn, CTR tính lại từ tổng, theo Objective.
3. So sánh chi nhánh HEAD / Q2 / Q7 trong cùng dòng sản phẩm 07 và 11.
4. Bài viết (Ad name) hiệu quả nhất theo chi phí mỗi tin nhắn, cộng qua mọi ad set dùng nó, gắn cờ 10 ID dạng khoa học.
5. Kiểm ngày Chủ nhật: đối chiếu lịch chạy với Ads Manager hoặc xuất lại 27/9, 4/10, 18/10.

### Câu hỏi mở
- Messaging có phải kết quả chính thay cho Conversions (toàn 0) không?
- CPC trên dashboard là chi phí mỗi link click (tự tính) hay CPC (All) như Ads Manager?
- Chủ nhật ít dòng là do tắt quảng cáo hay xuất thiếu?
- Nhóm 13_ và BR_ thuộc dòng sản phẩm nào?
- Reach hiển thị ở mức ngày hay chấp nhận tổng có trùng người?

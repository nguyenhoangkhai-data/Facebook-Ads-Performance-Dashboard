# PRD: Dashboard hiệu quả quảng cáo Facebook

Phiên bản 6, ngày 07/12/2026. Trạng thái: **Đã duyệt**.

> Cách góp ý: nhắn trực tiếp điều muốn sửa, ví dụ "bỏ bộ lọc chi nhánh", "đổi chỉ số chính sang retention 12 tháng", "gộp trang Dòng chảy vào Tổng quan". Khi đồng ý, trả lời "Duyệt PRD" để bắt đầu dựng dashboard.

## 1. Sản phẩm này là gì

Dashboard giúp người quản lý ngân sách quảng cáo thấy tiền đang chảy vào chiến dịch, dòng hoa, chi nhánh nào và chỗ nào ra tin nhắn rẻ hay đắt, để dồn ngân sách tuần tới vào chỗ hiệu quả và tắt chỗ kém.

| | |
|---|---|
| Người dùng | Người chạy quảng cáo Facebook của shop, quản lý ngân sách hằng tuần |
| Cách sử dụng | Xem hằng tuần, khoảng 10 phút, trước khi chỉnh ngân sách cho tuần sau. Xem trên máy tính. |
| Loại dashboard | Dashboard chiến thuật (tactical): đo tiến độ và phân tích đa chiều, có bộ lọc để đi sâu |
| Bài toán | Bài toán tối ưu: giảm chi phí mỗi tin nhắn với cùng ngân sách |

Dashboard hỗ trợ các quyết định:

- Dồn hay cắt ngân sách giữa các chiến dịch, dòng hoa, chi nhánh
- Tắt hoặc làm mới nhóm quảng cáo có chi phí mỗi tin nhắn cao
- Biết tin nhắn đắt do giá hiển thị (CPM) hay do nội dung ít người nhắn

Các câu hỏi dashboard phải trả lời được:

1. Chi phí mỗi tin nhắn đang tốt lên hay xấu đi so với kỳ trước?
2. Tiền đang dồn vào đâu, chỗ nào ra tin nhắn rẻ hay đắt?
3. Tin nhắn đắt là do mua hiển thị đắt hay do quảng cáo ít người nhắn tin?

## 2. Định dạng dashboard

- Hình thức: trang web một file, mở bằng trình duyệt trên máy tính, bố cục cho màn hình rộng từ 1440px, thu gọn được trên màn hình nhỏ.
- Giao diện: nền sáng, màu chủ đạo tím than và ngọc bích. Tối đa một thẻ KPI nổi bật nền tím than mỗi trang, dành cho chỉ số dẫn thông điệp.
- Số trang: 4 trang, gồm Tổng quan, Phân bổ ngân sách, Hiệu quả quảng cáo, Nhận định và đề xuất.
- Bộ lọc toàn báo cáo: Ngày, Chi nhánh, Dòng hoa, Mục tiêu. Không áp dụng cho trang Nhận định và đề xuất.
- Bộ lọc ngày: chọn khoảng từ ngày tới ngày hoặc chọn nhanh (14 ngày gần nhất, 7 ngày gần nhất, Tháng 10/2026, Toàn bộ dữ liệu). Mặc định 08/10-21/10/2026. Thẻ KPI so với khoảng ngày liền trước có cùng số ngày. Biểu đồ theo tuần luôn hiện toàn bộ trục thời gian và tô nền khoảng ngày đang chọn.
- Biểu đồ đổi được chiều phân tích hoặc chỉ số (field parameter): Biểu đồ tìm chỗ đắt và chỗ tốn tiền (trang Phân bổ ngân sách), Xu hướng CPM và tỷ lệ nhắn tin (trang Hiệu quả quảng cáo), So hiệu quả theo nhóm (trang Hiệu quả quảng cáo).
- Lọc chéo: bấm vào một thanh trong biểu đồ nhóm theo một chiều có trong bộ lọc để lọc toàn báo cáo.
- Mọi tiêu đề biểu đồ là một câu thông điệp có số, tự cập nhật theo bộ lọc. Nhóm quá nhỏ hiện "mẫu nhỏ" thay vì tỷ lệ gây hiểu sai.

## 2a. Quy ước trình bày

Các quy ước dưới đây áp dụng khi dựng giao diện. Chúng không đổi công thức hay con số, chỉ đổi cách hiển thị để người xem thấy ngay chỗ cần chú ý.

1. **Số tiền không kèm chữ đ.** Giá trị tiền hiện số trần (KPI, nhãn thanh, ô bảng, tiêu đề, trang đề xuất), không có chữ "đ" phía sau và tên chỉ số không kèm "(đ)". Đơn vị tiền ghi một lần dưới tên dashboard: "Đơn vị tiền: đồng".
   - Áp dụng ở: toàn bộ dashboard
   - Ví dụ: Thẻ KPI ghi "23.427"; tiêu đề ghi "CPM cao nhất 77.914"; tiền chi ghi "56,5M".
2. **Biểu đồ thanh: thanh thường nhạt, điểm nóng đậm.** Chỉ tô đậm nhóm cần chú ý, các thanh còn lại màu xám nhạt, giống quy ước trang Tổng quan.
   - Áp dụng ở: Tiền chi theo chi nhánh (tô chi nhánh tiêu nhiều nhất); So hiệu quả theo nhóm (CPM, chi phí link click từ 1,3 lần mức chung; tỷ lệ nhắn tin, CTR là 2 nhóm thấp nhất)
   - Ví dụ: Xem CPM theo dòng hoa: Hoa cắt cành 77.914, gấp khoảng 1,4 lần mức chung 55.413, nên được tô đậm.
3. **Bảng tô màu ô theo mức chung.** So từng ô với dòng tổng của chính bộ lọc đang chọn, theo hướng tốt của chỉ số: đỏ đậm là kém hơn từ 50%, đỏ nhạt là kém hơn từ 15%, xanh là tốt hơn từ 15%. Ô mẫu nhỏ không tô. Dưới bảng có chú giải màu.
   - Áp dụng ở: Bảng chiến dịch (chi phí mỗi tin nhắn, CTR, CPM); Bảng nhóm quảng cáo (chi phí mỗi tin nhắn, CPM, tin nhắn trên 1.000 lượt hiển thị, CTR)
   - Ví dụ: Cả kỳ dữ liệu, chiến dịch Trung thu 2022 tốn 66.523 mỗi tin nhắn, gấp 2,8 lần mức chung 23.427, nên ô này đỏ đậm.
4. **Dòng tiêu tiền mà không có tin nhắn nào được đánh dấu.** Dòng có tiền chi lớn hơn 0 và 0 tin nhắn: in đậm, vạch đỏ bên trái, gắn nhãn "0 tin nhắn".
   - Áp dụng ở: Bảng chiến dịch, Bảng nhóm quảng cáo
   - Ví dụ: Chiến dịch 13_HEAD_Campaign tiêu 28.537 ngày 17/10 mà 0 tin nhắn.
5. **Mũi tên so với kỳ trước ngay trong ô.** Ô chi phí mỗi tin nhắn của bảng chiến dịch có thêm mũi tên và phần trăm so với kỳ trước (đỏ là xấu đi, xanh là tốt lên). Khi khoảng ngày không có kỳ trước, tiêu đề cột ghi "(chưa có)" và ô để trống thay vì lặp chữ ở mọi dòng.
   - Áp dụng ở: Bảng chiến dịch
   - Ví dụ: "25.100 ▲8%" nghĩa là đắt hơn kỳ trước 8%.
6. **Bảng dễ đọc hơn.** Hàng tiêu đề nền xám, dòng xen kẽ màu nhạt, thanh trong ô tiền chi đậm hơn để so độ lớn bằng mắt.
   - Áp dụng ở: Mọi bảng
7. **Trục và nhãn gọn.** Trục ngày luôn có nhãn ngày cuối, các nhãn cách đều và không dính nhau; trục số rút gọn "20K" thay vì "20,0K"; nhãn dài trên biểu đồ thanh ngang xuống hai dòng, không bị cắt.
   - Áp dụng ở: Mọi biểu đồ

## 2b. Dữ liệu đầu vào và luật làm sạch

Dữ liệu thô đã được explore theo 2 nhóm (None, data:explore-data): 1 bảng, 14 vấn đề chất lượng, trong đó 5 vấn đề mức cao.

Bảng dùng để tính số là fb_ads_clean: một dòng là một quảng cáo trong một ngày, giữ nguyên mọi dòng của file thô, không khử trùng. Dựng từ FB_Ads_Report_2026-09-22.xlsx: Data, FB_Ads_Report_2026-09-23.xlsx: Data, FB_Ads_Report_2026-09-24.xlsx: Data, FB_Ads_Report_2026-09-25.xlsx: Data, FB_Ads_Report_2026-09-26.xlsx: Data, FB_Ads_Report_2026-09-27.xlsx: Data, FB_Ads_Report_2026-09-28.xlsx: Data, FB_Ads_Report_2026-09-29.xlsx: Data, FB_Ads_Report_2026-09-30.xlsx: Data, FB_Ads_Report_2026-10-01.xlsx: Data, FB_Ads_Report_2026-10-02.xlsx: Data, FB_Ads_Report_2026-10-03.xlsx: Data, FB_Ads_Report_2026-10-04.xlsx: Data, FB_Ads_Report_2026-10-05.xlsx: Data, FB_Ads_Report_2026-10-06.xlsx: Data, FB_Ads_Report_2026-10-07.xlsx: Data, FB_Ads_Report_2026-10-08.xlsx: Data, FB_Ads_Report_2026-10-09.xlsx: Data, FB_Ads_Report_2026-10-10.xlsx: Data, FB_Ads_Report_2026-10-11.xlsx: Data, FB_Ads_Report_2026-10-12.xlsx: Data, FB_Ads_Report_2026-10-13.xlsx: Data, FB_Ads_Report_2026-10-14.xlsx: Data, FB_Ads_Report_2026-10-15.xlsx: Data, FB_Ads_Report_2026-10-16.xlsx: Data, FB_Ads_Report_2026-10-17.xlsx: Data, FB_Ads_Report_2026-10-18.xlsx: Data, FB_Ads_Report_2026-10-19.xlsx: Data, FB_Ads_Report_2026-10-20.xlsx: Data, FB_Ads_Report_2026-10-21.xlsx: Data.

Mỗi luật dưới đây làm đổi số trên dashboard. Duyệt PRD là duyệt luôn các luật này; thêm, bỏ hoặc sửa câu luật sau khi duyệt thì phải duyệt lại.

| Mã | Luật | Lý do | Dòng ảnh hưởng | Trạng thái |
|---|---|---|---|---|
| CR-01 | Gộp sheet Data của mọi file FB_Ads_Report_YYYY-MM-DD.xlsx thành một bảng, giữ mọi dòng. Cột date là cột Reporting starts dạng yyyy-mm-dd. Lấy các cột Campaign name, Ad Set Name, Ad name (đọc dạng chữ), Objective, Spent, Impressions, Link clicks, Messaging, Post comments; bỏ hai cột trống col1, col2 và không dùng các cột tỷ lệ có sẵn (CTR, CPC, CPM, Frequency, Cost per 1,000 people reached, Cost per conversion), Reach và ba cột chuyển đổi. | Mỗi file là báo cáo một ngày; các cột tỷ lệ có sẵn là tỷ lệ từng dòng nên phải tính lại tổng chia tổng; Reach không cộng được; cột chuyển đổi toàn 0. | 1316 | Builder đề xuất |
| CR-02 | Cột branch (chi nhánh) lấy từ Campaign name tách theo dấu gạch dưới: nếu phần đầu là BR thì branch là BR; nếu phần thứ hai là HEAD, Q2 hoặc Q7 thì branch là phần đó; các tên còn lại (ví dụ 13_Campaigns Trung thu 2022) gán HEAD. | Tên chiến dịch theo mẫu <mã số>_<chi nhánh>_<dòng hoa>; ngân sách được tách theo chi nhánh. | 17 | Builder đề xuất |
| CR-03 | Cột product_line (dòng hoa) lấy từ phần trước dấu gạch dưới đầu tiên của Campaign name: 01 Embrace of Tana, 03 Dreamy, 04 Breezy, 05 Thiết kế, 07 Hoa cắt cành, 08 Daily Flower, 10 Lan hồ điệp, 11 Hỗn hợp, 13 Chiến dịch dịp lễ, BR Xây dựng thương hiệu. | Mã số đầu tên chiến dịch ứng 1:1 với dòng sản phẩm; mã 13 gồm ba chiến dịch dịp lễ; ba chiến dịch BR là chiến dịch tương tác và tiếp cận chung. | 1316 | Builder đề xuất |
| CR-04 | Cột week là chữ Tuần cộng ngày thứ Hai đầu tuần của cột date dạng dd/mm, ví dụ Tuần 21/09 (tuần từ thứ Hai đến Chủ nhật). | Biểu đồ xu hướng theo tuần. | 1316 | Builder đề xuất |
| CR-05 | Giữ mọi dòng có Impressions bằng 0 (quảng cáo không phân phối trong ngày), kể cả khi các dòng đó có Messaging lớn hơn 0; tin nhắn ở các dòng này được cộng vào số tin nhắn của ngày đó. | 58 dòng không có lượt hiển thị vẫn ghi tin nhắn, có thể là tin nhắn ghi nhận trễ từ quảng cáo đã chạy hôm trước. Ads Manager cũng cộng số này vào kết quả. | 58 | Đã xác nhận |
| CR-06 | Cột impr_k bằng Impressions chia 1.000, dùng làm mẫu số của CPM và tin nhắn trên 1.000 lượt hiển thị. | CPM và tin nhắn trên 1.000 hiển thị tính trên nghìn lượt hiển thị. | 1316 | Builder đề xuất |
| CR-07 | Cột objective lấy từ Objective và đổi nhãn: Messages thành Tin nhắn, Engagement thành Tương tác, Reach thành Tiếp cận. | Nhãn tiếng Việt trên dashboard. | 1316 | Builder đề xuất |

Vấn đề chất lượng không cần luật làm sạch:

- QI-FB-01: Không cần khoá quảng cáo: mọi chỉ số trên dashboard là tổng cộng dồn theo dòng, không đếm số quảng cáo riêng biệt, nên Ad name trùng không làm lệch số. Dashboard xem tới mức nhóm quảng cáo, không xuống mức Ad name.

## 3. Các chỉ số và công thức

Chỉ số chính:

| Chỉ số | Ý nghĩa | Cách tính | Tốt khi |
|---|---|---|---|
| Chi phí mỗi tin nhắn (chỉ số chính) | Chỉ số chính (NorthStar). Trung bình tốn bao nhiêu tiền để có một tin nhắn. | Tổng tiền chi chia tổng số tin nhắn | Giảm |
| Tiền chi | Đã tiêu bao nhiêu tiền quảng cáo. | Tổng cột Spent | Tùy bối cảnh |
| Số tin nhắn | Quảng cáo mang về bao nhiêu tin nhắn. | Tổng cột Messaging | Tăng |
| CPM | Giá mua 1.000 lượt hiển thị. | Tổng tiền chi chia tổng lượt hiển thị, nhân 1.000 | Giảm |
| Tin nhắn trên 1.000 lượt hiển thị | Quảng cáo biến hiển thị thành tin nhắn tốt đến đâu. | Tổng tin nhắn chia tổng lượt hiển thị, nhân 1.000. Chi phí mỗi tin nhắn = CPM chia chỉ số này | Tăng |

Mọi chỉ số hiển thị trên dashboard và công thức đã khai trong spec. Bảng này được khoá khi duyệt: đổi công thức sau khi duyệt thì phải duyệt lại. Cột Cách tính nêu đúng cột và điều kiện lọc sẽ được cài, đã đối chiếu bằng code với định nghĩa trong Data Contract và cube.

| Chỉ số | Dùng ở | Công thức | Cách tính | Tốt khi |
|---|---|---|---|---|
| Chi phí mỗi tin nhắn | Tổng quan / Chi phí mỗi tin nhắn; Phân bổ ngân sách / Biểu đồ tìm chỗ đắt và chỗ tốn tiền; Phân bổ ngân sách / Bảng chiến dịch; Hiệu quả quảng cáo / Bảng nhóm quảng cáo; Tổng quan / tiêu đề trang; Phân bổ ngân sách / tiêu đề trang; Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Tiền chi chia Số tin nhắn, tổng chia tổng sau khi lọc; dưới 5 tin nhắn hiện mẫu nhỏ | Tiền chi quảng cáo chia Số tin nhắn, tổng chia tổng sau khi lọc | Giảm |
| Tiền chi | Tổng quan / Tiền chi quảng cáo; Tổng quan / Tiền chi theo ngày; Phân bổ ngân sách / Biểu đồ tìm chỗ đắt và chỗ tốn tiền; Phân bổ ngân sách / Tiền chi theo chi nhánh; Phân bổ ngân sách / Bảng chiến dịch; Hiệu quả quảng cáo / Bảng nhóm quảng cáo; Tổng quan / tiêu đề trang; Tổng quan / Chi phí mỗi tin nhắn (câu chữ); Phân bổ ngân sách / tiêu đề trang; Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Tổng cột spent (Spent, VND) của bảng gộp, mọi dòng trong khoảng ngày và bộ lọc đang chọn | Tổng spent trên bảng fb_ads_clean | Tùy bối cảnh |
| Số tin nhắn | Tổng quan / Số tin nhắn; Tổng quan / Số tin nhắn theo ngày; Phân bổ ngân sách / Biểu đồ tìm chỗ đắt và chỗ tốn tiền; Phân bổ ngân sách / Tiền chi theo chi nhánh; Phân bổ ngân sách / Bảng chiến dịch; Hiệu quả quảng cáo / Bảng nhóm quảng cáo; Tổng quan / tiêu đề trang; Tổng quan / Chi phí mỗi tin nhắn (câu chữ); Phân bổ ngân sách / tiêu đề trang; Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Tổng cột messaging (Messaging) của mọi dòng, kể cả dòng không có lượt hiển thị, trong khoảng ngày và bộ lọc đang chọn | Tổng messaging trên bảng fb_ads_clean | Tăng |
| Chiến dịch Tin nhắn | Tổng quan / Chi phí mỗi tin nhắn theo ngày, 2 mục tiêu; Tổng quan / Chi phí mỗi tin nhắn theo dòng hoa; Tổng quan / Chi phí mỗi tin nhắn theo ngày, 2 mục tiêu (câu chữ); Nhận định và đề xuất / tiêu đề trang; Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Tiền chi chiến dịch Tin nhắn chia Tin nhắn từ chiến dịch Tin nhắn, tổng chia tổng sau khi lọc; dưới 5 tin nhắn hiện mẫu nhỏ | Tiền chi chiến dịch Tin nhắn chia Tin nhắn từ chiến dịch Tin nhắn, tổng chia tổng sau khi lọc | Giảm |
| Chiến dịch Tương tác | Tổng quan / Chi phí mỗi tin nhắn theo ngày, 2 mục tiêu; Tổng quan / Chi phí mỗi tin nhắn theo ngày, 2 mục tiêu (câu chữ); Nhận định và đề xuất / tiêu đề trang; Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Tiền chi chiến dịch Tương tác chia Tin nhắn từ chiến dịch Tương tác, tổng chia tổng sau khi lọc; dưới 5 tin nhắn hiện mẫu nhỏ | Tiền chi chiến dịch Tương tác chia Tin nhắn từ chiến dịch Tương tác, tổng chia tổng sau khi lọc | Giảm |
| Tin nhắn từ chiến dịch Tin nhắn | Tổng quan / Chi phí mỗi tin nhắn theo dòng hoa | Tổng cột messaging của các dòng có objective = Tin nhắn, trong khoảng ngày và bộ lọc đang chọn | Tổng messaging trên bảng fb_ads_clean, điều kiện objective bằng Tin nhắn | Tăng |
| CTR | Phân bổ ngân sách / Biểu đồ tìm chỗ đắt và chỗ tốn tiền; Phân bổ ngân sách / Bảng chiến dịch; Hiệu quả quảng cáo / CTR; Hiệu quả quảng cáo / So hiệu quả theo nhóm; Hiệu quả quảng cáo / Bảng nhóm quảng cáo | Link click chia Lượt hiển thị, tổng chia tổng sau khi lọc; dưới 1.000 lượt hiển thị hiện mẫu nhỏ | Link click chia Lượt hiển thị, tổng chia tổng sau khi lọc | Tăng |
| CPM | Phân bổ ngân sách / Bảng chiến dịch; Hiệu quả quảng cáo / CPM; Hiệu quả quảng cáo / Xu hướng CPM và tỷ lệ nhắn tin; Hiệu quả quảng cáo / So hiệu quả theo nhóm; Hiệu quả quảng cáo / Bảng nhóm quảng cáo; Hiệu quả quảng cáo / tiêu đề trang; Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Tiền chi chia Nghìn lượt hiển thị, tổng chia tổng sau khi lọc; dưới 1.000 lượt hiển thị hiện mẫu nhỏ | Tiền chi quảng cáo chia Nghìn lượt hiển thị, tổng chia tổng sau khi lọc | Giảm |
| Tin nhắn trên 1.000 lượt hiển thị | Hiệu quả quảng cáo / Tin nhắn trên 1.000 lượt hiển thị; Hiệu quả quảng cáo / So hiệu quả theo nhóm; Hiệu quả quảng cáo / Bảng nhóm quảng cáo; Hiệu quả quảng cáo / tiêu đề trang; Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Số tin nhắn chia Nghìn lượt hiển thị, tổng chia tổng sau khi lọc; dưới 1.000 lượt hiển thị hiện mẫu nhỏ | Số tin nhắn chia Nghìn lượt hiển thị, tổng chia tổng sau khi lọc | Tăng |
| Chi phí mỗi link click | Hiệu quả quảng cáo / Chi phí mỗi link click; Hiệu quả quảng cáo / So hiệu quả theo nhóm | Tiền chi chia Link click, tổng chia tổng sau khi lọc; dưới 10 link click hiện mẫu nhỏ | Tiền chi quảng cáo chia Link click, tổng chia tổng sau khi lọc | Giảm |
| Lượt hiển thị | Hiệu quả quảng cáo / So hiệu quả theo nhóm | Tổng cột impressions (Impressions) của mọi dòng trong khoảng ngày và bộ lọc đang chọn | Tổng impressions trên bảng fb_ads_clean | Tùy bối cảnh |
| Tiền chi chiến dịch Tương tác | Tổng quan / Chi phí mỗi tin nhắn theo ngày, 2 mục tiêu (câu chữ); Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Tổng cột spent của các dòng có objective = Tương tác (Objective Engagement), trong khoảng ngày và bộ lọc đang chọn | Tổng spent trên bảng fb_ads_clean, điều kiện objective bằng Tương tác | Tùy bối cảnh |
| Tin nhắn từ chiến dịch Tương tác | Nhận định và đề xuất / Nhận định và đề xuất (câu chữ) | Tổng cột messaging của các dòng có objective = Tương tác, trong khoảng ngày và bộ lọc đang chọn | Tổng messaging trên bảng fb_ads_clean, điều kiện objective bằng Tương tác | Tăng |

Chỉ số thành phần, không hiển thị, chỉ dùng để tính các chỉ số trên:

| Chỉ số | Công thức | Cách tính |
|---|---|---|
| Tiền chi chiến dịch Tin nhắn | Tổng cột spent của các dòng có objective = Tin nhắn (Objective Messages), trong khoảng ngày và bộ lọc đang chọn | Tổng spent trên bảng fb_ads_clean, điều kiện objective bằng Tin nhắn |
| Link click | Tổng cột link_clicks (Link clicks) trong khoảng ngày và bộ lọc đang chọn | Tổng link_clicks trên bảng fb_ads_clean |
| Nghìn lượt hiển thị | Tổng cột impr_k (Impressions chia 1.000) trong khoảng ngày và bộ lọc đang chọn | Tổng impr_k trên bảng fb_ads_clean |

## 4. Cấu trúc dashboard

| Trang | Câu hỏi trả lời | Thông điệp chính |
|---|---|---|
| Tổng quan | Chi phí mỗi tin nhắn đang tốt lên hay xấu đi so với kỳ trước? | Mỗi tin nhắn tốn 22.753: tiền chi 30,2M, mang về 1.329 tin nhắn |
| Phân bổ ngân sách | Tiền đang dồn vào đâu, chỗ nào ra tin nhắn rẻ hay đắt? | Chi nhánh HEAD tiêu nhiều nhất 20,2M; chiến dịch tốn tiền nhất là 07_HEAD_Hoa cat canh (5,2M), mỗi tin nhắn chung 22.753 |
| Hiệu quả quảng cáo | Tin nhắn đắt là do mua hiển thị đắt hay do quảng cáo ít người nhắn tin? | CPM 51.875, tỷ lệ nhắn tin 2,28 tin trên 1.000 lượt hiển thị |
| Nhận định và đề xuất | Tuần tới nên làm gì với ngân sách? | Dồn tiền về chiến dịch Tin nhắn: mỗi tin nhắn ở đó tốn 17.160, so với 51.948 ở chiến dịch Tương tác |

Các con số trong thông điệp là số thật tính từ dữ liệu hiện tại và đã được kiểm tra bằng code.

### 4.1. Trang Tổng quan

- Câu hỏi trả lời: Chi phí mỗi tin nhắn đang tốt lên hay xấu đi so với kỳ trước?
- Thông điệp chính: "Mỗi tin nhắn tốn 22.753: tiền chi 30,2M, mang về 1.329 tin nhắn"

Phác thảo bố cục:

```
+------------------------+------------------------+------------------------+
| Chi phí mỗi tin nhắn   | Tiền chi quảng cáo     | Số tin nhắn            |
| [KPI nổi bật]          | [KPI]                  | [KPI]                  |
+------------------------+------------------------+------------------------+
| Tiền chi theo ngày     | Số tin nhắn theo ngày  | Chi phí mỗi tin nhắn … |
| [Đường]                | [Đường]                | [Đường]                |
|                        |                        |                        |
+------------------------+------------------------+------------------------+
| Chi phí mỗi tin nhắn theo dòng hoa                                       |
| [Thanh ngang]                                                            |
|                                                                          |
+--------------------------------------------------------------------------+
```

**Tầng 1. Chỉ số chính**

| Thẻ | Giá trị hiện tại | So sánh | Ý nghĩa |
|---|---|---|---|
| Chi phí mỗi tin nhắn (nổi bật) | 22.753 | -3,9% so với kỳ trước | Trả lời ngay: mỗi tin nhắn đang đắt lên hay rẻ đi. |
| Tiền chi quảng cáo | 30,2M | +18,7% so với kỳ trước | Cho biết đã tiêu nhiều hơn hay ít hơn kỳ trước. |
| Số tin nhắn | 1.329 | +23,5% so với kỳ trước | Cho biết kết quả mang về nhiều hơn hay ít hơn kỳ trước. |

**Tầng 2. Biểu đồ phân tích**

1. **Tiền chi theo ngày** (Biểu đồ đường)
   - Hiển thị: Tiền chi theo ngày
   - Thông điệp: "Cả kỳ dữ liệu: tiền chi cao nhất 3,0M ngày 2026-10-21, thấp nhất 1,3M ngày 2026-09-27"
   - Ý nghĩa: Thấy ngân sách mỗi ngày đang tăng hay giảm và ngày nào tiêu bất thường.
   - Tương tác: thay đổi theo bộ lọc
2. **Số tin nhắn theo ngày** (Biểu đồ đường)
   - Hiển thị: Số tin nhắn theo ngày
   - Thông điệp: "Cả kỳ dữ liệu: tin nhắn nhiều nhất 125 ngày 2026-10-21, ít nhất 55 ngày 2026-10-04"
   - Ý nghĩa: Thấy kết quả mỗi ngày có đi cùng chiều với tiền chi không.
   - Tương tác: thay đổi theo bộ lọc
3. **Chi phí mỗi tin nhắn theo ngày, 2 mục tiêu** (Biểu đồ đường)
   - Hiển thị: Chiến dịch Tin nhắn và Chiến dịch Tương tác theo ngày
   - Thông điệp: "Cả kỳ dữ liệu (toàn bộ dữ liệu). Chiến dịch Tương tác tiêu 11,1M, mỗi tin nhắn tốn 51.948, so với 17.160 ở chiến dịch Tin nhắn"
   - Ý nghĩa: Thấy chiến dịch Tin nhắn và Tương tác đang đắt lên hay rẻ đi, và có đi ngược chiều nhau không.
   - Tương tác: thay đổi theo bộ lọc
4. **Chi phí mỗi tin nhắn theo dòng hoa** (Biểu đồ thanh ngang)
   - Hiển thị: Chiến dịch Tin nhắn theo dòng hoa; kèm tin nhắn từ chiến dịch Tin nhắn trong nhãn; có đường mức chung để so sánh; tô đậm nhóm từ 1,5 lần mức chung và tin nhắn từ chiến dịch Tin nhắn từ 20
   - Thông điệp: "Chỉ so chiến dịch Tin nhắn: Chiến dịch dịp lễ đắt nhất 67.934 mỗi tin nhắn, bằng 4,0 lần mức chung"
   - Ý nghĩa: So công bằng các dòng hoa chạy cùng mục tiêu Tin nhắn để biết nên dồn tiền cho dòng nào.
   - Tương tác: bấm vào thanh để lọc toàn báo cáo theo nhóm đó; thay đổi theo bộ lọc

### 4.2. Trang Phân bổ ngân sách

- Câu hỏi trả lời: Tiền đang dồn vào đâu, chỗ nào ra tin nhắn rẻ hay đắt?
- Thông điệp chính: "Chi nhánh HEAD tiêu nhiều nhất 20,2M; chiến dịch tốn tiền nhất là 07_HEAD_Hoa cat canh (5,2M), mỗi tin nhắn chung 22.753"

Phác thảo bố cục:

```
+------------------------------------+-------------------------------------+
| Biểu đồ tìm chỗ đắt và chỗ tốn ti… | Tiền chi theo chi nhánh             |
| [Thanh ngang]                      | [Thanh ngang]                       |
|                                    |                                     |
+------------------------------------+-------------------------------------+
| Bảng chiến dịch                                                          |
| [Bảng]                                                                   |
|                                                                          |
+--------------------------------------------------------------------------+
```

**Tầng 2. Biểu đồ phân tích**

1. **Biểu đồ tìm chỗ đắt và chỗ tốn tiền** (Biểu đồ thanh ngang)
   - Hiển thị: Chi phí mỗi tin nhắn theo chiến dịch; kèm số tin nhắn trong nhãn; có đường mức chung để so sánh; tô đậm nhóm từ 1,5 lần mức chung và số tin nhắn từ 20
   - Thông điệp: "Trong các nhóm từ 20 tin nhắn, 07_Q7_Hoa cat canh đắt nhất: 91.204 mỗi tin nhắn, bằng 4,0 lần mức chung"
   - Ý nghĩa: Tự đổi chiều (chiến dịch, dòng hoa, chi nhánh, mục tiêu) và chỉ số để tìm chỗ nên cắt hoặc dồn tiền.
   - Tương tác: chọn chiều phân tích: Chiến dịch, Dòng hoa, Chi nhánh, Mục tiêu; chọn chỉ số: Chi phí mỗi tin nhắn, Tiền chi, Số tin nhắn, CTR; thay đổi theo bộ lọc
2. **Tiền chi theo chi nhánh** (Biểu đồ thanh ngang)
   - Hiển thị: Tiền chi theo chi nhánh; kèm số tin nhắn trong nhãn; tô đậm 1 nhóm cao nhất
   - Thông điệp: "HEAD tiêu nhiều nhất 20,2M, chiếm 66,8% tiền chi"
   - Ý nghĩa: Thấy ngân sách đang dồn vào chi nhánh nào trước khi so hiệu quả.
   - Tương tác: bấm vào thanh để lọc toàn báo cáo theo nhóm đó; thay đổi theo bộ lọc

**Tầng 3. Bảng chi tiết**

1. **Bảng chiến dịch** (Bảng)
   - Hiển thị: các cột Tiền chi, Số tin nhắn, Chi phí mỗi tin nhắn, Chi phí mỗi tin nhắn kỳ trước, CTR, CPM theo chiến dịch
   - Tiêu đề: "Chi tiết theo chiến dịch"
   - Ý nghĩa: Tra số từng chiến dịch và so chi phí mỗi tin nhắn với kỳ trước trước khi chỉnh ngân sách.
   - Tương tác: thay đổi theo bộ lọc

### 4.3. Trang Hiệu quả quảng cáo

- Câu hỏi trả lời: Tin nhắn đắt là do mua hiển thị đắt hay do quảng cáo ít người nhắn tin?
- Thông điệp chính: "CPM 51.875, tỷ lệ nhắn tin 2,28 tin trên 1.000 lượt hiển thị"

Phác thảo bố cục:

```
+-----------------+-----------------+-----------------+--------------------+
| CPM             | Tin nhắn trên … | CTR             | Chi phí mỗi link … |
| [KPI]           | [KPI nổi bật]   | [KPI]           | [KPI]              |
+-----------------+-----------------+-----------------+--------------------+
| Xu hướng CPM và tỷ lệ nhắn tin     | So hiệu quả theo nhóm               |
| [Đường]                            | [Thanh ngang]                       |
|                                    |                                     |
+------------------------------------+-------------------------------------+
| Bảng nhóm quảng cáo                                                      |
| [Bảng]                                                                   |
|                                                                          |
+--------------------------------------------------------------------------+
```

**Tầng 1. Chỉ số chính**

| Thẻ | Giá trị hiện tại | So sánh | Ý nghĩa |
|---|---|---|---|
| CPM | 51.875 | -12,8% so với kỳ trước | Giá mua hiển thị tăng thì tin nhắn đắt lên dù nội dung không đổi. |
| Tin nhắn trên 1.000 lượt hiển thị (nổi bật) | 2,28 | -9,2% so với kỳ trước | Đo nội dung quảng cáo kéo được người nhắn tin tốt đến đâu. |
| CTR | 0,9% | 0,0 điểm so với kỳ trước | Cho biết quảng cáo có hấp dẫn để người xem bấm vào không. |
| Chi phí mỗi link click | 5.740 | -8,1% so với kỳ trước | Giá của một lượt bấm link, dùng so với chi phí mỗi tin nhắn. |

**Tầng 2. Biểu đồ phân tích**

1. **Xu hướng CPM và tỷ lệ nhắn tin** (Biểu đồ đường)
   - Hiển thị: CPM theo ngày
   - Thông điệp: "Cả kỳ dữ liệu, CPM cao nhất 70.937 ngày 2026-10-05, thấp nhất 41.645 ngày 2026-10-11"
   - Ý nghĩa: Thấy giá hiển thị hay tỷ lệ nhắn tin thay đổi trước, để biết nên sửa giá thầu hay sửa nội dung.
   - Tương tác: chọn chỉ số: CPM, Tin nhắn trên 1.000 lượt hiển thị, CTR, Chi phí mỗi tin nhắn; thay đổi theo bộ lọc
2. **So hiệu quả theo nhóm** (Biểu đồ thanh ngang)
   - Hiển thị: CPM theo dòng hoa; kèm lượt hiển thị trong nhãn; có đường mức chung để so sánh; tô đậm nhóm từ 1,3 lần mức chung
   - Thông điệp: "Hoa cắt cành có CPM cao nhất 79.247, bằng 1,5 lần mức chung"
   - Ý nghĩa: Tìm nhóm có giá hiển thị đắt hoặc nội dung ít người nhắn để sửa đúng chỗ.
   - Tương tác: chọn chiều phân tích: Dòng hoa, Chiến dịch, Chi nhánh; chọn chỉ số: CPM, Tin nhắn trên 1.000 lượt hiển thị, CTR, Chi phí mỗi link click; bấm vào thanh để lọc toàn báo cáo theo nhóm đó; thay đổi theo bộ lọc

**Tầng 3. Bảng chi tiết**

1. **Bảng nhóm quảng cáo** (Bảng)
   - Hiển thị: các cột Tiền chi, Số tin nhắn, Chi phí mỗi tin nhắn, CPM, Tin nhắn trên 1.000 lượt hiển thị, CTR theo nhóm quảng cáo
   - Tiêu đề: "15 nhóm quảng cáo tiêu nhiều tiền nhất"
   - Ý nghĩa: Chọn nhóm quảng cáo cụ thể để tắt, giảm hoặc tăng ngân sách.
   - Tương tác: thay đổi theo bộ lọc

### 4.4. Trang Nhận định và đề xuất

- Câu hỏi trả lời: Tuần tới nên làm gì với ngân sách?
- Thông điệp chính: "Dồn tiền về chiến dịch Tin nhắn: mỗi tin nhắn ở đó tốn 17.160, so với 51.948 ở chiến dịch Tương tác"
- Trang này không áp dụng bộ lọc.

Phác thảo bố cục:

```
+--------------------------------------------------------------------------+
| Nhận định và đề xuất                                                     |
| [Nhận xét và bảng hành động]                                             |
|                                                                          |
+--------------------------------------------------------------------------+
```

Trang gồm hai phần:

1. **Nhận xét tổng quan:** 4-6 gạch đầu dòng, mỗi dòng là một nhận định có số, đi từ bức tranh chung tới điểm yếu lớn nhất và giới hạn của dữ liệu.
2. **Bảng hành động đề xuất và insight làm căn cứ:** mỗi dòng một hành động theo thứ tự triển khai, kèm mục tiêu, chỉ số đo lường thành công, rủi ro cần theo dõi; cột bên phải là các số liệu làm căn cứ.

## 5. Ngoài phạm vi

- Doanh thu, ROAS, chi phí mỗi đơn: cột Conversions và Conversion values bằng 0 ở mọi dòng
- Reach (số người tiếp cận): không cộng được qua ngày và quảng cáo
- Phân tích từng mẫu quảng cáo (Ad name): file không có mã quảng cáo riêng, cùng Ad name dùng cho nhiều quảng cáo
- Tin nhắn có thành đơn hay không: cần dữ liệu bán hàng

## 6. Cần anh/chị xác nhận

1. Cách tách chi nhánh và dòng hoa từ tên chiến dịch đã đúng chưa (đặc biệt nhóm BR và mã 13)?
2. Ba ngày Chủ nhật 27/09, 04/10, 18/10 ít dòng hơn hẳn: do tắt quảng cáo hay xuất file thiếu?

## Phụ lục. Dữ liệu và cách xử lý

- Nguồn: 30 file báo cáo ngày FB_Ads_Report, 22/09 đến 21/10/2026, 1.316 dòng, tổng tiền chi 59.449.146 đ. Ngày 21/10 là số liệu test.
- Không dùng các cột tỷ lệ có sẵn (CTR, CPM, CPC) vì là tỷ lệ từng dòng; mọi tỷ lệ tính lại bằng tổng chia tổng.
- Chi phí mỗi link click tự tính, khác cột CPC (All) của Facebook (chia cho mọi loại click).

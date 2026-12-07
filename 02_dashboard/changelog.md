# Changelog dashboard FB Ads

## Vòng 1 (critic v1: UI-UX 6, Tư duy phân tích 6, 11 lỗi lớn)
- Title các trang đổi từ liệt kê số sang câu kết luận có hướng.
- Trục ngày hiển thị dd/mm; nhãn phần trăm có số thập phân.
- Explorer trang Phân bổ: chi phí mỗi tin nhắn chỉ xếp hạng nhóm từ 20 tin nhắn.
- Trang Nhận định và đề xuất: gộp 6 bullet và 4 hành động từ subagent đề xuất.
- BD-01: title chart chế độ cả kỳ dữ liệu ghi rõ "Cả kỳ dữ liệu" để không lẫn với khoảng ngày đang lọc.

## Vòng 2 (critic v2: UI-UX 7, Tư duy phân tích 6, 3 lỗi lớn)
- Thêm token {chg.x} để title nói rõ tăng hay giảm bao nhiêu phần trăm so với kỳ trước.
- Title trang Hiệu quả nêu hướng của CPM, tỷ lệ nhắn tin và chi phí mỗi tin nhắn.
- Bullet 3 và hành động 2 dùng CPM của chính dòng Hoa cắt cành; rủi ro ghi rõ.

## Vòng 3 (critic v3: UI-UX 7, Tư duy phân tích 8, 0 lỗi lớn, 27 lỗi nhỏ)
- Hết 3 vòng theo quy trình. 27 lỗi nhỏ ghi "bỏ qua có lý do" trong qc_dashboard/qc_log.md
  (chữ và bố cục; giới hạn runtime; 1 lỗi cần duyệt lại PRD; tên chiến dịch giữ nguyên văn Ads Manager).

## Vòng 4 (07/12/2026, theo yêu cầu người dùng: "sửa 3 lỗi trước, thêm format cho bảng vì nhìn đơn điệu")
- Yêu cầu ghi vào PRD v4, mục 2a "Quy ước trình bày", người dùng duyệt 07/12 00:32. Cấu trúc, công thức, con số không đổi.
- Tiền có đơn vị " đ" ở mọi chỗ; tên chỉ số bỏ "(đ)".
- Biểu đồ thanh: chi nhánh tiêu nhiều nhất tô đậm; So hiệu quả theo nhóm tô nhóm kém theo từng chỉ số.
- Bảng: tô ô đỏ/xanh so với dòng tổng, dòng tiêu tiền mà 0 tin nhắn in đậm kèm nhãn, mũi tên so kỳ trước trong ô chi phí mỗi tin nhắn, cột kỳ trước ghi "(chưa có)" khi không có kỳ trước, header nền xám, dòng xen kẽ, chú giải màu.
- Trục ngày luôn có 20/10, nhãn không dính; trục số "20K"; nhãn dài xuống 2 dòng.
- Kiểm lại: 102 trạng thái khớp cube, 3 lượt bấm ngẫu nhiên không lỗi, 58 câu kiểm toán sinh lại.
- qc_log: RV-15, 16, 17, 18, 38, 39, 40, 42, 45 ghi "đã sửa, chưa xác nhận" (chờ critic chấm lại).

## Vòng 5 (07/12/2026, người dùng: "bỏ chữ đ khỏi số")
- PRD v5: quy ước 1 đổi thành "Số tiền không kèm chữ đ"; đơn vị ghi một lần dưới tên dashboard ("Đơn vị tiền: đồng"). Người dùng duyệt 07/12 00:42.
- Bỏ đơn vị khỏi định dạng mọi chỉ số tiền; tên chỉ số vẫn không kèm "(đ)". Kiểm lại: 102 trạng thái khớp, 3 lượt bấm ngẫu nhiên không lỗi.

## Cập nhật dữ liệu (07/12/2026): thêm ngày 21/10
- Thêm FB_Ads_Report_2026-10-21.xlsx (43 dòng). Người dùng chọn "Cập nhật luôn, cả file test": file này là số liệu giả để thử refresh, ghi chú dưới tên dashboard và trên trang đề xuất.
- Bảng sạch: 30 file, 1.316 dòng, tiền chi 59.449.146, 2.536 tin nhắn; đối chiếu tổng với file thô khớp 5/5 cột, CTR và CPM từng dòng khớp 1.251/1.251.
- Ngày cuối, khoảng mặc định (08/10 đến 21/10) và các nút chọn nhanh giờ tự lấy theo ngày cuối của dữ liệu, không còn gõ tay. Câu lý do của CR-05 tự đếm (58 dòng, 63 tin nhắn).
- PRD v6, cấu trúc và công thức không đổi. Kiểm lại: 102 trạng thái khớp, 3 lượt bấm ngẫu nhiên không lỗi, 58 câu kiểm toán sinh lại.

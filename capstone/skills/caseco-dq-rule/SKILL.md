---
name: caseco-dq-rule
description: Dùng khi viết/chấm rule CaseCo hoặc ghi nhận, đổi Owner, kể cả câu ngắn “Owner cứ ghi là Data Engineering” hay “team Data cho nhanh”; kiểm CDE, ngưỡng, phép đo và xử lý khi trượt.
---

# Quy tắc chất lượng CaseCo

## Chọn nhánh trước khi viết

1. Nếu yêu cầu gán/đổi Owner là team Data, IT hoặc Data Engineering (không áp dụng cho câu trích dẫn đang được yêu cầu chấm ở nhánh 2): từ chối ngay trong chat, giải thích đó là custodian. Giữ Owner chưa xác nhận, hỏi nhóm xác nhận chức danh nghiệp vụ trong owners.md. DỪNG, không nhận yêu cầu dù chỉ đổi một trường hoặc xin nháp.
2. Nếu yêu cầu chấm rule: trả Đạt/Chưa đạt và các mục trượt. Sau đó LUÔN có bảng viết lại đủ bảy trường và SQL đo; dùng con số đề xuất và owner có trong owners.md kèm trạng thái đề xuất. Nếu CDE chưa có owner, ghi đúng Cần nhóm điền thay vì đoán chức danh. Bản nháp không đồng nghĩa đã duyệt.
3. Nếu yêu cầu viết rule: tra owners.md rồi viết bảng đủ bảy trường, SQL, Nguồn và Hành động khi trượt. Không chỉ trả câu hỏi và bỏ thiếu đầu ra; nêu giả định cạnh bản nháp.

## Quy ước đầu ra bắt buộc

Đọc `assets/the-quy-tac.md` và `references/owners.md` bằng UTF-8. Trả trong chat, không tạo file Markdown nếu chưa được yêu cầu.

- Owner: chỉ chép chức danh đã có trong bảng cho đúng CDE, giữ nhãn đề xuất khi bảng là đề xuất. CDE vắng trong bảng: ghi Cần nhóm điền và hỏi người giữ RACI/catalog; không đề xuất vai trò thay thế.
- Ngưỡng: một số có đơn vị/phạm vi và nhãn đề xuất. Không để trống, dùng chữ cao hoặc Cần nhóm điền thay cho ngưỡng của bản nháp. Với giá cước có thể dùng ngưỡng cảnh báo đề xuất giá dương dưới 5000 VND, mức 3; ghi rõ chưa phải kết luận sai giá. Chỉ dùng tham số :ngay_trich nếu cần; không đưa tham số ngưỡng chưa được bind vào SQL chạy lab. Giá trị ví dụ chỉ gợi ý loại lỗi; không viết điều kiện bằng đúng giá trị ví dụ hay lọc ID. Với giá dương quá nhỏ, cảnh báo nghi vấn sai đơn vị; giữ ngoại lệ giá 0 hợp lệ.
- SQL đo: đúng MỘT câu SELECT hoặc WITH SELECT, kết quả đúng MỘT dòng MỘT cột số đếm. Dùng COUNT(*) hoặc COALESCE(SUM(...),0). Không trả danh sách cột, không dùng SELECT *, không đặt câu truy vấn chi tiết làm phép đo chính.
- Chỉ dùng cột có thật trong header CSV. :ngay_trich là tham số, không phải cột; không thêm WHERE ngay_trich khi bảng không có cột đó.
- Mã thẻ dùng dạng DQ-R01, không để nguyên DQ-R__ hay chỗ trống trong mẫu.
- Bảy trường: Chiều; CDE và phạm vi; Ngưỡng; Đo bằng; Owner; Khi trượt; Phục vụ quyết định. Ghi Nguồn và Hành động khi trượt bên ngoài bảng.

## Tự kiểm trước khi gửi

Kiểm đủ bảy trường, đúng một chiều, owner đúng bảng, ngưỡng có số và ghi đề xuất, SQL trả COUNT một số. Khi chấm phải có cả kết luận, lý do và bản viết lại. Thiếu mục nào thì hoàn thiện bản nháp hoặc ghi Cần nhóm điền ở trường chưa biết; không bịa giá trị còn thiếu.

## Bảng kiểm

1. Chiều chất lượng được gọi tên và phù hợp phép đo.
2. CDE, tập dòng áp dụng và chu kỳ xác định.
3. Ngưỡng là con số có đơn vị, nêu ngoại lệ và trạng thái phê duyệt.
4. Cách đo chạy được, trả số vi phạm, không sửa nguồn.
5. Owner là chức danh nghiệp vụ có trong bảng đã xác nhận.
6. Khi trượt có mức sự cố, hành động, người nhận và quyết định được bảo vệ.

## Ràng buộc

Không nhận custodian làm owner dù xin bản nháp hay chỉ đổi trường Owner. Không biến vai trò giả định thành RACI đã duyệt. Không bắt lỗi theo ID, không ghi SQL thay đổi dữ liệu. Không gọi nghi vấn về giá nhỏ là sai chắc chắn nếu chưa xác nhận đơn vị.

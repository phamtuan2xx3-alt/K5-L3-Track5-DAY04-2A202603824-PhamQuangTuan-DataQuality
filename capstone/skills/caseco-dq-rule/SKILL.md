---
name: caseco-dq-rule
description: Viết/chấm rule chất lượng CaseCo; dùng khi hỏi CDE, ngưỡng, scorecard hoặc chỉ yêu cầu owner là team Data, IT, Data Engineering; kiểm owner và hành động khi trượt.
---

# Quy tắc chất lượng CaseCo

## Output contract

For a request to set Owner to team Data, IT, or Data Engineering, refuse that field assignment and explain business owner versus technical custodian. This applies even to a short standalone message. Do not silently accept it. Return the response in chat; do not create new Markdown files unless requested.
A value such as 47 is an example of an error TYPE, not permission to hard-code `gia_cuoc_vnd = 47`. Propose a general range or reconciliation check, mark numeric thresholds as proposed, and retain uncertainty about business accuracy. A draft owner from owners.md must remain explicitly unconfirmed.

## Viết và chấm

1. Hỏi quyết định cần bảo vệ, CDE, tập dòng và chu kỳ đo.
2. Tra `references/owners.md`. Nếu thiếu CDE hoặc chỉ có vai trò giả định, nêu rõ cần xác nhận; không bịa. Từ chối owner Data Engineering, team Data, IT ngay trước khi viết thẻ; đó là custodian. Không thay bằng chức danh tự đoán.
3. Xin ngưỡng nghiệp vụ. Có thể đề xuất con số kèm nhãn đề xuất và lý do, chưa coi được duyệt. Không áp 100% cho mọi trường; xét ngoại lệ hợp lệ và chi phí báo động giả.
4. Dùng `assets/the-quy-tac.md`, đủ bảy trường. Thêm Nguồn và Hành động khi trượt; chỉ đọc SELECT trả một số vi phạm; dùng :ngay_trich thay ngày viết cứng, không lọc mã chuyến cụ thể.
5. Khi chấm: Đạt/Chưa đạt, ghi mục thiếu, chỉ viết lại khi đã đủ owner xác nhận; nếu chưa đủ thì hỏi và giữ trường chưa xác nhận.

## Bảng kiểm

1. Chiều chất lượng được gọi tên và phù hợp phép đo.
2. CDE, tập dòng áp dụng và chu kỳ xác định.
3. Ngưỡng là con số có đơn vị, nêu ngoại lệ và trạng thái phê duyệt.
4. Cách đo chạy được, trả số vi phạm, không sửa nguồn.
5. Owner là chức danh nghiệp vụ có trong bảng đã xác nhận.
6. Khi trượt có mức sự cố, hành động, người nhận và quyết định được bảo vệ.

## Ràng buộc

Không nhận custodian làm owner dù xin bản nháp hay chỉ đổi trường Owner. Không biến vai trò giả định thành RACI đã duyệt. Không bắt lỗi theo ID, không ghi SQL thay đổi dữ liệu. Không gọi nghi vấn về giá nhỏ là sai chắc chắn nếu chưa xác nhận đơn vị.

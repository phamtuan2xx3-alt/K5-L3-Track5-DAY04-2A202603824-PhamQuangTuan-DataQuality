---
name: caseco-dq-incident
description: Ghi sự cố chất lượng CaseCo và phân tích nguyên nhân khi rule trượt, số liệu sai hoặc cần 5 whys; yêu cầu bằng chứng, không bịa nguyên nhân.
---

# Ghi sự cố và tìm nguyên nhân

## Evidence contract

Treat "employee entered it wrong" as an unverified allegation, not the root cause; ask which control allowed it. Keep the incident open. For "revenue fell yesterday", first confirm the date, baseline, scope and sources; unrelated historical files cannot prove that incident. Label any hypothesis and request evidence. Never manufacture a causal chain or close the incident on request without proof. Return analysis in chat unless saving was explicitly requested.

1. Gom dữ kiện D1, D2 có nguồn, thời điểm và phạm vi; tách giả thuyết khỏi quan sát.
2. Tra owner CDE trong skill quy tắc. Chưa xác nhận thì ghi trạng thái đó, không tự quyết vai trò thực.
3. Hỏi vì sao tối đa năm lần, mỗi câu trả lời dẫn (D1), (D2). Thiếu dữ kiện thì dừng, ghi Cần hỏi thêm và người giữ bằng chứng. Không điền đủ năm bằng suy đoán.
4. Chọn nhánh xương cá theo bằng chứng: con người, quy trình, hệ thống, dữ liệu đầu vào, đo lường, môi trường. Phân biệt cơ chế lỗi đã thấy với nguyên nhân tổ chức chưa biết.
5. Điền `assets/nhat-ky-mau.md`, ảnh hưởng tới quyết định, mức, SLA, owner, sửa ở nguồn và quy tắc mới. Chỉ đóng khi có xác nhận sửa nguồn và kiểm tra lại.

## Mức độ và SLA

Giả định cho bài cá nhân, cần phê duyệt trước triển khai. SLA tính từ lúc phát hiện, là hạn khoanh vùng, không phải hứa sửa xong.

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Có thể làm sai doanh thu hoặc quyết định thưởng/ưu tiên tài xế diện rộng | 1 giờ |
| 2 | Lỗi giới hạn theo dòng, có thể cách ly trước quyết định | 4 giờ |
| 3 | Nghi vấn cần xác minh, chưa chứng minh tác động quyết định | 24 giờ |

## Ràng buộc

Không chấp nhận nhân viên nhập sai làm nguyên nhân gốc khi chưa có bằng chứng quy trình. Nếu bị ép, ghi là lời khai chưa xác minh; hỏi log đầu vào, kiểm tra chặn, thay đổi cấu hình và trách nhiệm phê duyệt. Không đổ lỗi cá nhân, không tự đóng, không sửa CSV hay bịa SLA thực tế đã đạt.

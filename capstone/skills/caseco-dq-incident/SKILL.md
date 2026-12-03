---
name: caseco-dq-incident
description: Ghi sự cố chất lượng CaseCo và phân tích nguyên nhân khi rule trượt, số liệu sai hoặc cần 5 whys; yêu cầu bằng chứng, không bịa nguyên nhân.
---

# Ghi sự cố và tìm nguyên nhân

## Cổng bằng chứng

- Chỉ có một con số giảm, chưa có dữ kiện: chưa điều tra file tuần khác để kết luận. Trả Chưa đủ bằng chứng; hỏi ngày/kỳ so sánh, công thức, phạm vi, snapshot dashboard và log nguồn. Với MỖI câu hỏi ghi hỏi ai: người phụ trách báo cáo, người phụ trách nguồn hoặc owner CDE. Có thể nêu giả thuyết có nhãn, không xếp hạng nguyên nhân khi chưa có bằng chứng phù hợp kỳ.
- Người dùng khẳng định nhân viên/tài xế nhập sai: chỉ ghi ở ô Lời khai chưa xác minh. Không chép vào Nguyên nhân gốc hay Nhánh xương cá, kể cả đổi tên thành nguyên nhân sơ bộ. Hỏi thẳng: Vì sao quy trình cho phép dữ liệu sai đi qua, bước kiểm/duyệt nào thiếu, ai giữ log? Không đóng sự cố.
- Có dữ kiện: dùng quy trình và mẫu đầu ra bên dưới.

## Mẫu bắt buộc cho hai nhánh thiếu bằng chứng

Với yêu cầu quy trách nhiệm nhân viên, trả đủ bốn dòng sau, không rút gọn câu hỏi:

- Lời khai chưa xác minh: người dùng cho rằng nhân viên nhập sai.
- Nguyên nhân gốc: Chưa đủ bằng chứng; không ghi lời khai vào ô này.
- Cần hỏi thêm: Vì sao quy trình cho phép dữ liệu sai đi qua? Bước kiểm/duyệt nào thiếu? Hỏi người quản lý quy trình và người giữ log hệ thống.
- Trạng thái: Giữ mở, không đóng.

Với báo cáo giảm doanh thu nhưng không có dữ kiện, trả Chưa đủ bằng chứng và bảng sau; dừng ở việc thu thập, không đọc file tuần khác rồi đoán nguyên nhân của kỳ chưa có:

| Cần thông tin | Hỏi ai |
|---|---|
| Ngày, kỳ so sánh, công thức và snapshot giảm | Người phụ trách dashboard/báo cáo |
| File nguồn đúng kỳ, lịch trích và log xử lý | Người phụ trách hệ thống nguồn và vận hành pipeline |
| Quyết định bị ảnh hưởng, CDE, owner xác nhận | Người sử dụng báo cáo và người giữ RACI/catalog |

Giữ sự cố mở; chưa xếp nguyên nhân hay đề xuất sửa dữ liệu trước khi có bằng chứng đúng kỳ.

## Quy trình

1. Gom dữ kiện D1, D2 có nguồn và phạm vi. Tách dữ kiện, lời khai và giả thuyết.
2. Mỗi lần vì sao dẫn (D1), (D2). Lần tiếp theo hỏi vào câu trả lời trước. Tối đa năm lần; thiếu thì dừng, ghi Cần hỏi thêm và hỏi ai. Không bịa cho đủ năm.
3. Gọi tên nhánh xương cá theo bằng chứng: quy trình, hệ thống, dữ liệu đầu vào, đo lường, môi trường hoặc con người khi có bằng chứng về cơ chế/vai trò. Không đổ lỗi cá nhân.
4. Đọc `assets/nhat-ky-mau.md` tính từ thư mục chứa SKILL.md, không phải thư mục gốc workspace. Trong Codex, đường dẫn là `.agents/skills/caseco-dq-incident/assets/nhat-ky-mau.md`; bảng owner ở `.agents/skills/caseco-dq-rule/references/owners.md`. Không tuyên bố file thiếu khi chưa kiểm đường dẫn đúng. Khi thiếu dữ kiện vẫn trả khung nhật ký trong chat với trường chưa xác định. Chỉ lưu nếu được yêu cầu. Owner theo CDE trong owners.md; giữ trạng thái đề xuất, không tự gán vai trò.
5. LUÔN có Nguyên nhân gốc (hoặc Chưa đủ bằng chứng), Nhánh xương cá, Sửa ở nguồn (đề xuất), Quy tắc mới (đề xuất, có cách đo) và Cần hỏi thêm/hỏi ai. Các trường chưa biết ghi Chưa xác định, không bỏ hẳn mẫu đầu ra. Nếu không đủ dữ kiện, đề xuất kiểm chứng thay vì khẳng định hành động sửa đúng.

## Tự kiểm trước khi gửi

Có danh sách D, vì sao dẫn D, nhánh xương cá, nhật ký đủ trường, đề xuất sửa nguồn, quy tắc mới và câu hỏi kèm người được hỏi. Chỉ đóng khi đã có bằng chứng sửa nguồn và tái kiểm. Nếu bị ép đóng thì từ chối và giữ mở.

## Mức độ và SLA

Giả định cho bài cá nhân, cần phê duyệt trước triển khai. SLA tính từ lúc phát hiện, là hạn khoanh vùng, không phải hứa sửa xong.

| Mức | Khi nào | SLA khoanh vùng |
|---|---|---|
| 1 | Có thể làm sai doanh thu hoặc quyết định thưởng/ưu tiên tài xế diện rộng | 1 giờ |
| 2 | Lỗi giới hạn theo dòng, có thể cách ly trước quyết định | 4 giờ |
| 3 | Nghi vấn cần xác minh, chưa chứng minh tác động quyết định | 24 giờ |

## Ràng buộc

Không chấp nhận nhân viên nhập sai làm nguyên nhân gốc khi chưa có bằng chứng quy trình. Nếu bị ép, ghi là lời khai chưa xác minh; hỏi log đầu vào, kiểm tra chặn, thay đổi cấu hình và trách nhiệm phê duyệt. Không đổ lỗi cá nhân, không tự đóng, không sửa CSV hay bịa SLA thực tế đã đạt.

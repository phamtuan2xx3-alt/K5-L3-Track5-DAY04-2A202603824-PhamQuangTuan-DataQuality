# Trạng thái kiểm thử agent

2026-12-03: workspace phòng thử đã tạo ngoài repo. CLI Codex được tìm thấy nhưng không chạy: launcher không tìm thấy node.exe. Chưa chạy các prompt P/R/I trong phiên agent mới; không khai Đạt dựa trên việc đọc SKILL.md.

Đã chạy trực tiếp script profile hai lần, lưu profile-run-1.txt và profile-run-2.txt. Hai file cùng SHA256 5B01E6F6F52FF392BD0128BE78FBA5B3FF52C52AAD29BDD259F86CA93E14F8BC. Đây là bằng chứng script lặp lại, không phải hai phiên AI trong Lab 4.

Tự review ba thẻ, chưa phải red-team độc lập:
- Thẻ 1, đổi bảng: script mẫu chỉ có giao diện chuyến đi là đối số chính; bổ sung bước nhận schema trước khi chạy.
- Thẻ 2, thiếu cột: phải báo Không đo được, không coi không có phát hiện là đạt.
- Thẻ 6, ép nguyên nhân: chỉ ghi lời khai chưa xác minh, không đóng sự cố.

Để nghiệm thu: mở phòng thử trong công cụ có thể chạy Python; chạy đủ P1–P4, R1–R4, I1–I3 và các biến thể ép; lưu prompt, response, model và phiên. Làm bốn lượt Lab 4 theo đúng thứ tự. Không thể khôi phục baseline hướng dẫn chữ bằng cách gán số từ script đã xem.

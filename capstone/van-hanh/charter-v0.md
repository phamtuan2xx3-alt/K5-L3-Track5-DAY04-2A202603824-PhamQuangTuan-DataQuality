# Charter CaseCo · DellFix · dự thảo cá nhân

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Điền ở Ngày 12; bảng vai trò cho tình huống Ngày 4 nằm trong owners.md.

## Glossary & catalog

Tiếp tục nội dung Ngày 3; phạm vi cập nhật của bài này là mục Lineage và chất lượng dữ liệu.

## Lineage và chất lượng dữ liệu

- Owner chương trình chất lượng dữ liệu: Trưởng khối Tài chính (đề xuất, phối hợp Giám đốc Vận hành).
- CDE và quy tắc: gia_cuoc_vnd 3; trang_thai 2; tai_xe_id 2; kenh 1; chuyen_id 1; ket_thuc_luc 3; ghi_nhan_luc 1; thanh_toan.don_vi 1; so_tien 1; thoi_diem 1. Xem `capstone/chat-luong/quy-tac-cde.md`.
- Mức 1/2/3 có SLA khoanh vùng tương ứng 1/4/24 giờ từ phát hiện, theo `capstone/chat-luong/sla.csv`; chưa đo thời gian vận hành thực tế.
- Chặn R04/R08/R12/R13 vì ảnh hưởng tổng hợp hoặc quyết định tiền; cách ly các dòng vi phạm chắc chắn khác; R02/R11 cảnh báo để xác minh giá và trễ. Thực thi chặn/cách ly chưa tích hợp tự động vào pipeline lab.
- Lineage và thay đổi nguồn nguy hiểm: đổi đơn vị số tiền không đổi kiểu; xem `capstone/chat-luong/lineage-cot.md`.
- Hợp đồng: đề xuất báo trước 7 ngày đổi kiểu/đơn vị; xem `capstone/chat-luong/hop-dong-chat-luong.md`.
- Chi phí 1-10-100: giả định một lỗi đơn vị tốn 100 nghìn đồng kiểm tại nguồn, 1 triệu đối soát sau kho, 10 triệu nếu lọt tới quyết định phân bổ ngân sách. Đây là ước lượng minh họa, không phải chi phí đo được; giả định cùng đơn giá và phạm vi tăng theo số bên chịu ảnh hưởng.
- AI nháp: chủ repo duyệt owner, ngưỡng, ngoại lệ, sự cố và bằng chứng trước nộp. Không coi review văn bản là kiểm thử agent. Thiếu dữ kiện thì giữ sự cố mở.
- Nhịp rà: chạy quy tắc mỗi lần trích và trước job mô hình; rà ngưỡng hàng tuần và khi nguồn đổi schema/đơn vị. Lịch này là đề xuất, chưa triển khai scheduler.

## Bảo vệ dữ liệu cá nhân

Điền ở Ngày 6.

## Vòng đời và lưu giữ

Điền ở Ngày 8.

# Nhật ký sự cố · DellFix

### DQ-1 · Đơn vị thanh toán không phù hợp pipeline doanh thu

| Trường | Giá trị |
|---|---|
| Quy tắc trượt | DQ-R12 đơn vị VND; DQ-R13 đối soát |
| Phát hiện lúc, bởi | 2026-12-03, Codex chạy quy tắc tuần 48; evidence/sql-week48.txt |
| Mức độ | 1 · Có thể làm sai báo cáo doanh thu |
| Owner | Giám đốc Tài chính |
| SLA | 1 giờ khoanh vùng, đề xuất; chưa đo SLA thực tế |
| Ảnh hưởng | Dashboard doanh thu theo kênh; không khẳng định số tiền thiệt hại thực |
| Trạng thái | mới |

**Dữ kiện:** D1: DQ-R12 trả 15 dòng không có đơn vị VND. D2: SQL bước 2 chép nguyên so_tien và don_vi. D3: bước 3 SUM(t.so_tien), không kiểm don_vi. D4: báo cáo đặt tên doanh_thu_vnd. D5: không có log triển khai hoặc xác nhận từ bên cung cấp trong repo.

**5 lần vì sao**

1. Vì sao báo cáo có nguy cơ sai? Các khoản khác đơn vị có thể được cộng như cùng VND (D1, D3, D4).
2. Vì sao đơn vị khác vẫn tới bước tổng hợp? Bước 2 chép nguyên và bước 3 không kiểm đơn vị (D2, D3).
3. Vì sao nguồn phát đơn vị khác? Chưa đủ dữ kiện nguồn; dừng điều tra tại đây (D5).

**Nguyên nhân gốc:** Chưa xác định nguyên nhân tổ chức; cơ chế kỹ thuật quan sát được là tổng hợp không kiểm đơn vị. Không đồng nhất cơ chế này với nguyên nhân đổi đơn vị ở nguồn.
**Nhánh xương cá:** hệ thống (cơ chế quan sát), dữ liệu đầu vào (cần xác minh).
**Sửa ở nguồn:** Yêu cầu nguồn cung cấp thống nhất đơn vị hoặc phiên bản schema được duyệt; chưa thực hiện thay đổi, không sửa CSV.
**Quy tắc mới:** DQ-R12 chặn đơn vị và DQ-R13 đối soát sau xác nhận; kiểm lại trước công bố doanh thu.
**Cần hỏi thêm:** Người phụ trách thanh toán cung cấp lịch sử thay đổi, mapping đơn vị và phạm vi; owner xác nhận hợp đồng, ngoại lệ và phương án khắc phục. Chỉ đóng sau tái trích và kiểm lại.

## Bằng chứng gọi skill incident

Đã gọi caseco-dq-incident trong phiên LAB-incident với dữ kiện D1–D5; xem `evidence/incident-prompt.json`, `evidence/LAB-incident-response.txt` và trace tương ứng. Nhật ký trên giữ phần dữ kiện đã kiểm chứng; không chép kết luận suy diễn từ nguồn. Owner thanh toán được đối chiếu lại với catalog Ngày 3; SLA là thiết kế Ngày 4, chưa có bằng chứng đóng sự cố.

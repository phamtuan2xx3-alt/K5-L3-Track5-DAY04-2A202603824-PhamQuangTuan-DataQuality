# Hợp đồng chất lượng · DellFix · dự thảo

**Bên cung cấp:** Ứng dụng chuyến đi và hệ thống thanh toán CaseCo.
**Bên sử dụng:** Pipeline doanh thu và nhóm mô hình tài xế.
**Owner hợp đồng (chức danh):** Trưởng khối Tài chính phối hợp Giám đốc Vận hành (vai trò đề xuất, chưa ký).

| Cột | Kiểu | Đơn vị hoặc định dạng | Miền giá trị hợp lệ | Quy tắc (mã) | Chiều ODCS |
|---|---|---|---|---|---|
| chuyen_di.gia_cuoc_vnd | INTEGER | VND | Không âm; bắt buộc khi hoàn thành; giá nhỏ cần xác minh | DQ-R01, DQ-R02, DQ-R14 | accuracy, completeness, conformity |
| chuyen_di.trang_thai | TEXT | Mã phân loại | hoan_thanh hoặc huy, không trống | DQ-R03, DQ-R04 | completeness, conformity |
| chuyen_di.tai_xe_id | TEXT | TX và 4 chữ số | Bắt buộc khi hoàn thành; cần master xác nhận danh tính | DQ-R05, DQ-R06 | completeness, conformity |
| chuyen_di.kenh | TEXT | Mã kênh | ung_dung, doi_tac, doanh_nghiep | DQ-R07 | conformity |
| thanh_toan.so_tien | INTEGER | VND | Tổng thanh toán thành công cùng chuyến lệch giá không quá 1000 VND, giả định không có thanh toán tách chưa hoàn tất | DQ-R13 | consistency |
| thanh_toan.don_vi | TEXT | Mã đơn vị | VND | DQ-R12 | conformity |

## Thay đổi và vi phạm

**Số ngày báo trước khi đổi kiểu hoặc đơn vị:** 7
**Khi bên cung cấp vi phạm hợp đồng, ai quyết định chặn pipeline:** Trưởng khối Tài chính với doanh thu, Giám đốc Vận hành với quyết định tài xế; kỹ thuật thực thi theo SLA đã duyệt.
**dbt contract có bắt được đổi đơn vị không:** Không nếu kiểu vẫn là INTEGER. Quy tắc đơn vị/miền/đối soát và cam kết thay đổi mới phát hiện được.

Bảy ngày và dung sai là giả định đề xuất. Cần thống nhất phụ phí, hoàn tiền, nhiều giao dịch mỗi chuyến và thời hạn đối soát trước khi dùng thật; chưa có chữ ký nhà cung cấp.

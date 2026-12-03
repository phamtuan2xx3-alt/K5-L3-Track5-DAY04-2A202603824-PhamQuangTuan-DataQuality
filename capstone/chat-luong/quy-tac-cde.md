# Thẻ quy tắc · DellFix

Owner kế thừa catalog bài nhóm GI Ngày 3 theo owners.md; ngưỡng và SLA là lựa chọn thiết kế của bài Ngày 4. Chạy hằng ngày lúc 06:00 trước các đầu ra; kiểm lại trước feature job 07:00 thứ Hai.

### DQ-R01 · Giá có mặt

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | chuyen_di.gia_cuoc_vnd · chuyến hoàn thành |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R01, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

### DQ-R02 · Giá nhỏ cần xác minh đơn vị

| Trường | Giá trị |
|---|---|
| Chiều | Chính xác |
| CDE và phạm vi | chuyen_di.gia_cuoc_vnd · chuyến hoàn thành có giá dương dưới 5000 VND; chỉ là nghi vấn |
| Ngưỡng | 0 nghi vấn dưới 5000 VND mỗi lần trích; chỉ cảnh báo (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R02, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 3, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 24 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cảnh báo

### DQ-R03 · Trạng thái có mặt

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | chuyen_di.trang_thai · mọi chuyến |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R03, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

Tuần 48 có thể không vi phạm; giữ quy tắc phòng ngừa và kiểm bằng fixture tổng hợp.

### DQ-R04 · Trạng thái đúng miền

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | chuyen_di.trang_thai · trạng thái không trống |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R04, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 1, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 1 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** chặn

### DQ-R05 · Tài xế có mặt

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | chuyen_di.tai_xe_id · chuyến hoàn thành |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R05, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

### DQ-R06 · Định dạng tài xế

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | chuyen_di.tai_xe_id · tài xế không trống; không chứng minh trùng danh tính |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R06, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

### DQ-R07 · Miền kênh

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | chuyen_di.kenh · mọi chuyến |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R07, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

### DQ-R08 · Mã chuyến duy nhất

| Trường | Giá trị |
|---|---|
| Chiều | Duy nhất |
| CDE và phạm vi | chuyen_di.chuyen_id · số dòng thừa theo mã, không tự xóa |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R08, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 1, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 1 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** chặn

### DQ-R09 · Thứ tự thời gian

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | chuyen_di.ket_thuc_luc · chuyến có hai thời điểm hợp lệ |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R09, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

### DQ-R10 · Kết thúc không tương lai

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | chuyen_di.ket_thuc_luc · chuyến có giờ kết thúc |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R10, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

### DQ-R11 · Độ trễ vào kho

| Trường | Giá trị |
|---|---|
| Chiều | Kịp thời |
| CDE và phạm vi | chuyen_di.ghi_nhan_luc · mọi chuyến có ghi nhận; so với kết thúc hoặc đặt |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R11, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 3, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 24 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cảnh báo

### DQ-R12 · Đơn vị tiền

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | thanh_toan.don_vi · mọi thanh toán |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R12, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 1, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 1 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** chặn

### DQ-R13 · Đối soát thanh toán

| Trường | Giá trị |
|---|---|
| Chiều | Nhất quán |
| CDE và phạm vi | thanh_toan.so_tien · thanh toán thành công VND, chuyến hoàn thành có mã duy nhất; tổng thanh toán so giá, dung sai 1000 VND |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R13, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 1, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 1 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** chặn

### DQ-R14 · Giá không âm

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | chuyen_di.gia_cuoc_vnd · mọi chuyến có giá; giá 0 hợp lệ không bị coi là âm |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R14, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

### DQ-R15 · Thanh toán không tương lai

| Trường | Giá trị |
|---|---|
| Chiều | Hợp lệ |
| CDE và phạm vi | thanh_toan.thoi_diem · mọi thanh toán có thời điểm |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R15, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Tài chính |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

### DQ-R16 · Giờ kết thúc có mặt

| Trường | Giá trị |
|---|---|
| Chiều | Đầy đủ |
| CDE và phạm vi | chuyen_di.ket_thuc_luc · chuyến hoàn thành |
| Ngưỡng | 0 dòng vi phạm mỗi lần trích (đề xuất) |
| Đo bằng | dq_rules.sql DQ-R16, SELECT trả số vi phạm; 06:00 hằng ngày |
| Owner | Giám đốc Vận hành |
| Khi trượt | Mở sự cố mức 2, báo người dùng dashboard và nhóm mô hình; khoanh vùng trong 4 giờ |
| Phục vụ quyết định | Doanh thu theo kênh, ưu tiên chuyến và thưởng tài xế |

**Nguồn:** Codex; cách đo được kiểm bằng SQL và dữ liệu tổng hợp · **Hành động khi trượt:** cách ly

Tuần 48 có thể không vi phạm; giữ quy tắc phòng ngừa và kiểm bằng fixture tổng hợp.

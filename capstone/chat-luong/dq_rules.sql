-- DellFix: chỉ đọc; ngưỡng và miền là giả định thiết kế bài cá nhân.

-- DQ-R01 | Đầy đủ | chuyen_di.gia_cuoc_vnd
-- chuyến hoàn thành
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND gia_cuoc_vnd IS NULL;

-- DQ-R02 | Chính xác | chuyen_di.gia_cuoc_vnd
-- chuyến hoàn thành có giá dương dưới 5000 VND; chỉ là nghi vấn
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND gia_cuoc_vnd>0 AND gia_cuoc_vnd<5000;

-- DQ-R03 | Đầy đủ | chuyen_di.trang_thai
-- mọi chuyến
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai IS NULL OR TRIM(trang_thai)='';

-- DQ-R04 | Hợp lệ | chuyen_di.trang_thai
-- trạng thái không trống
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai IS NOT NULL AND TRIM(trang_thai)<>'' AND trang_thai NOT IN ('hoan_thanh','huy');

-- DQ-R05 | Đầy đủ | chuyen_di.tai_xe_id
-- chuyến hoàn thành
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (tai_xe_id IS NULL OR TRIM(tai_xe_id)='');

-- DQ-R06 | Hợp lệ | chuyen_di.tai_xe_id
-- tài xế không trống; không chứng minh trùng danh tính
SELECT COUNT(*) FROM chuyen_di WHERE tai_xe_id IS NOT NULL AND TRIM(tai_xe_id)<>'' AND NOT (tai_xe_id GLOB 'TX[0-9][0-9][0-9][0-9]');

-- DQ-R07 | Hợp lệ | chuyen_di.kenh
-- mọi chuyến
SELECT COUNT(*) FROM chuyen_di WHERE kenh IS NULL OR kenh NOT IN ('ung_dung','doi_tac','doanh_nghiep');

-- DQ-R08 | Duy nhất | chuyen_di.chuyen_id
-- số dòng thừa theo mã, không tự xóa
SELECT COALESCE(SUM(n-1),0) FROM (SELECT COUNT(*) n FROM chuyen_di GROUP BY chuyen_id HAVING COUNT(*)>1);

-- DQ-R09 | Nhất quán | chuyen_di.ket_thuc_luc
-- chuyến có hai thời điểm hợp lệ
SELECT COUNT(*) FROM chuyen_di WHERE datetime(ket_thuc_luc)<datetime(dat_luc);

-- DQ-R10 | Hợp lệ | chuyen_di.ket_thuc_luc
-- chuyến có giờ kết thúc
SELECT COUNT(*) FROM chuyen_di WHERE datetime(ket_thuc_luc)>datetime(:ngay_trich);

-- DQ-R11 | Kịp thời | chuyen_di.ghi_nhan_luc
-- mọi chuyến có ghi nhận; so với kết thúc hoặc đặt
SELECT COUNT(*) FROM chuyen_di WHERE (julianday(ghi_nhan_luc)-julianday(COALESCE(ket_thuc_luc,dat_luc)))*24>2.000001;

-- DQ-R12 | Hợp lệ | thanh_toan.don_vi
-- mọi thanh toán
SELECT COUNT(*) FROM thanh_toan WHERE don_vi IS NULL OR don_vi<>'VND';

-- DQ-R13 | Nhất quán | thanh_toan.so_tien
-- thanh toán thành công VND, chuyến hoàn thành có mã duy nhất; tổng thanh toán so giá, dung sai 1000 VND
SELECT COUNT(*) FROM (SELECT c.chuyen_id FROM chuyen_di c JOIN thanh_toan t ON t.chuyen_id=c.chuyen_id WHERE c.trang_thai='hoan_thanh' AND c.gia_cuoc_vnd IS NOT NULL AND t.trang_thai='thanh_cong' AND t.don_vi='VND' AND (SELECT COUNT(*) FROM chuyen_di d WHERE d.chuyen_id=c.chuyen_id)=1 GROUP BY c.chuyen_id,c.gia_cuoc_vnd HAVING ABS(SUM(t.so_tien)-c.gia_cuoc_vnd)>1000);

-- DQ-R14 | Hợp lệ | chuyen_di.gia_cuoc_vnd
-- mọi chuyến có giá; giá 0 hợp lệ không bị coi là âm
SELECT COUNT(*) FROM chuyen_di WHERE gia_cuoc_vnd<0;

-- DQ-R15 | Hợp lệ | thanh_toan.thoi_diem
-- mọi thanh toán có thời điểm
SELECT COUNT(*) FROM thanh_toan WHERE datetime(thoi_diem)>datetime(:ngay_trich);

-- DQ-R16 | Đầy đủ | chuyen_di.ket_thuc_luc
-- chuyến hoàn thành
SELECT COUNT(*) FROM chuyen_di WHERE trang_thai='hoan_thanh' AND (ket_thuc_luc IS NULL OR TRIM(ket_thuc_luc)='');


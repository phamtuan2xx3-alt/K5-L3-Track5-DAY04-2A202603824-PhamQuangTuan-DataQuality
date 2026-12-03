# Phiếu săn lỗi · DellFix · tự khảo sát

Mốc đối chiếu 2026-11-30 06:00; ngưỡng trễ 24 giờ là giả định của bài cá nhân.

| Dòng | Chuyến | Lỗi hay nghi vấn | Chiều | Bằng chứng | Phe thấy đau nhất |
|---|---|---|---|---|---|
| 1 | CX1001 | Sạch | — | Các trường hiện diện; kênh và trạng thái thuộc miền; thứ tự thời gian phù hợp. | Tài chính |
| 2 | CX1002 | Lỗi | Đầy đủ | Chuyến hoàn thành nhưng gia_cuoc_vnd trống. | Tài chính |
| 3 | CX1003 | Lỗi | Hợp lệ | kenh = Doi tac không thuộc mã chuẩn doi_tac. | Marketing |
| 4 | CX1004 | Lỗi | Nhất quán | ket_thuc_luc 08:05 trước dat_luc 08:20. | Data Science |
| 5 | CX1005 | Lỗi | Kịp thời | Ghi nhận 25/11 10:15 so với kết thúc 22/11 09:01, trễ hơn 24 giờ giả định. | Tài chính |
| 6 | CX1005 | Lỗi | Duy nhất | chuyen_id CX1005 trùng dòng 5; không xóa khi chưa xác nhận bản chuẩn. | Tài chính |
| 7 | CX1007 | Nghi vấn | Chính xác | Giá 47 có thể lệch đơn vị; cần đối chiếu nguồn, chưa khẳng định giá đúng. | Tài chính |
| 8 | CX1008 | Nghi vấn | Duy nhất | TX0023-B có thể là định danh khác của TX0023; cần bảng ánh xạ tài xế. | Data Science |
| 9 | CX1009 | Lỗi | Hợp lệ | Kết thúc tháng 12 sau thời điểm trích và sau ghi nhận tháng 11. | Data Science |
| 10 | CX1010 | Lỗi | Hợp lệ | gia_cuoc_vnd = -45000 ngoài miền không âm. | Tài chính |

**Cặp chấm chéo là:** Không có, bài làm cá nhân với Codex hỗ trợ.
**Điểm cần xác nhận:** dòng 7 về đơn vị, dòng 8 về danh tính; không biến nghi vấn thành kết luận đã được nghiệp vụ xác nhận.

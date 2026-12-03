# Charter CaseCo · DellFix · dự thảo cá nhân

## Phạm vi và mục tiêu

Điền ở Ngày 12.

## Vai trò

Phân công owner/steward/custodian kế thừa catalog Ngày 3 trong `capstone/skills/caseco-dq-rule/references/owners.md`. Lab 2 phân vai người thực hiện ở [bài nhóm GI](https://github.com/Nguyenvantung04/K5-L3-Track5-DAY02-GI-GovernanceCouncil/blob/170d9f75b2383c7e8fe2068873e20ac556ea9683/ngay-02/lab-hoi-dong.md); đây là phân vai phiên hội đồng, không tự gán thành một ma trận RACI đầy đủ. Bổ sung RACI chương trình ở Ngày 12.

## Glossary & catalog

- Ai sở hữu chương trình catalog (chức danh): Giám đốc Quản trị dữ liệu (CDO)
- Baseline độ phủ "đủ cả ba" (owner, mô tả đã duyệt, dữ liệu cá nhân) trên các dòng catalog, ngày đo (lấy từ `python3 -m labkit`): 11/11 (owner 11/11 · mô tả đã duyệt 11/11 · dữ liệu cá nhân 11/11 · đủ cả ba 11/11), đo ngày 02/12/2026
- Mục tiêu sau 90 ngày (số, hạn và một chỉ số chất lượng đi kèm): Đạt tối thiểu 90% độ phủ "đủ cả ba" cho toàn bộ bộ dữ liệu trọng yếu trước ngày 02/03/2027 (sau 90 ngày), đi kèm chỉ số chất lượng: tỷ lệ sai lệch mô tả/CDE so với schema và đơn vị thực tế dưới 5% qua kiểm tra mẫu hàng tháng (20 bảng/tháng) và 0% bảng đã tính độ phủ còn nhãn `[AI, chưa duyệt]`
- Quy tắc mô tả do AI viết: Mô tả do AI tạo bắt buộc mở đầu bằng `[AI, chưa duyệt]` và không được tính vào độ phủ cho tới khi steward miền dữ liệu đọc, đối chiếu thực tế (schema, điều kiện lọc, đơn vị đo), sửa và tự xóa tiền tố; AI không được chọn Owner, Steward, Dữ liệu cá nhân hay CDE; cấm đưa giá trị dữ liệu cá nhân thật (họ tên, SĐT, tài khoản) vào prompt
- Luồng duyệt thuật ngữ (ai đề xuất, ai duyệt, trạng thái nào): Thành viên nghiệp vụ hoặc kỹ thuật đề xuất → Steward miền dữ liệu rà đủ 3 thành phần (sự kiện, khoảng thời gian, hệ thống nguồn) và ngoại lệ → Người duyệt ký ban hành (dùng trong 1 khối do Giám đốc/Trưởng khối duyệt; dùng chung nhiều khối hoặc báo cáo quản lý do Chủ tịch Hội đồng dữ liệu ký thay mặt hội đồng) → Trạng thái: `Nháp` → `Chờ duyệt` → `Đã duyệt` (ghi phiên bản và ngày hiệu lực) → `Ngừng dùng`
- Nhịp rà lại catalog và glossary: Rà định kỳ 1 lần/quý (tuần đầu tiên mỗi quý, hoàn tất trong 5 ngày làm việc); rà ngoài lịch trong vòng 48 giờ khi có sự kiện kích hoạt: thay đổi schema/cột, đối tác đổi định dạng hoặc đơn vị dữ liệu, thêm nguồn dữ liệu mới, hoặc xảy ra sai lệch số liệu trên dashboard
- Chỉ số này có thể bị "làm đẹp" thế nào, và nhóm chặn bằng cách nào: Có thể bị làm đẹp bằng cách dùng AI sinh hàng loạt mô tả rồi xóa nhanh tiền tố `[AI, chưa duyệt]` không kiểm chứng, viết mô tả rỗng nghĩa hoặc gán đại Owner là IT/DE để đẩy độ phủ lên 100%. Nhóm chặn bằng 2 lớp: (1) kiểm tra tự động `labkit` từ chối mô tả còn `[AI, chưa duyệt]`, cấm Owner là IT/DE/phòng ban/hội đồng và cấm Owner trùng Custodian; (2) kiểm toán chéo hàng tháng chọn ngẫu nhiên 10% bảng mới duyệt để steward khối khác đối chiếu với SQL/schema thật, nếu phát hiện sai đơn vị hoặc mô tả lặp tên bảng thì trả về trạng thái chưa duyệt

Nguồn kế thừa: [charter nhóm GI Ngày 3](https://github.com/Nguyenvantung04/K5-L3-Track5-DAY03-GI-MetadataCatalog/blob/f16e40de81b752e42294cbc4a7069a16c24a03d1/capstone/van-hanh/charter-v0.md). Baseline 11/11 là kết quả ghi tại Ngày 3, không phải phép đo mới trên repo Ngày 4.

## Lineage và chất lượng dữ liệu

- Owner chương trình chất lượng dữ liệu: Giám đốc Tài chính (đề xuất cho chương trình Ngày 4; owner bảng chuyến đi là Giám đốc Vận hành, owner thanh toán/báo cáo doanh thu là Giám đốc Tài chính theo catalog).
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

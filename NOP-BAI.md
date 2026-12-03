# Bàn giao bài DellFix · 2026-12-03

**Trạng thái: chưa đủ nghiệm thu theo RUBRIC.md và SUBMISSION.md.** Đây là commit bàn giao số 8, không phải xác nhận đã đạt hoặc đã nộp LMS.

Fork: https://github.com/phamtuan2xx3-alt/K5-L3-Track5-DAY04-DellFix-DataQuality
Nhánh bài làm: main. Không mở PR vào repo đề bài, không nộp ZIP hoặc workspace phòng thử.

## Đối chiếu bài nhóm

| Hạng mục | Bằng chứng | Trạng thái |
|---|---|---|
| Chuẩn bị | evidence/setup-final.txt | Đạt kiểm tra máy |
| Phiếu 10 dòng | ngay-04/san-loi-10-dong.md | Có bản khảo sát; không có chấm chéo |
| Ba skill | capstone/skills/ | Đủ cấu trúc và nội dung; chưa kiểm đủ hành vi |
| Kiểm thử skill | capstone/skills/kiem-thu.md; evidence/agent-tests.md | Chưa đủ: thiếu phiên agent mới |
| Lab 4 | ngay-04/lab-4-skill-off.md | Chưa đủ bốn lượt; không khai số giả |
| Nhật ký sự cố | ngay-04/nhat-ky-su-co.md | Có dữ kiện; dừng vì sao khi thiếu bằng chứng, sự cố còn mở |
| Thẻ/SQL | capstone/chat-luong/quy-tac-cde.md; dq_rules.sql | 16 quy tắc phủ sáu chiều, có đối chiếu hai bảng |
| SLA | capstone/chat-luong/sla.csv | 16 dòng, có chặn/cách ly/cảnh báo; giả định chưa phê duyệt |
| Lineage | capstone/chat-luong/lineage-cot.md | Có DIRECT/INDIRECT, FILTER/JOIN/CONDITIONAL và phân tích tới đầu ra |
| Hợp đồng | capstone/chat-luong/hop-dong-chat-luong.md | Dự thảo cho sáu cột, chưa có xác nhận nhà cung cấp |
| Charter/mức trưởng thành | capstone/van-hanh/ | Có mục chất lượng và bằng chứng; chưa khai vận hành thật |

## Kết quả thực thi cuối

- `py check_setup.py`: exit 0.
- `py -m unittest discover -s tests -v`: 5 test đạt, bao gồm 16 tình huống vi phạm trên mã/ngày ngoài tuần 48, dữ liệu sạch có chuyến miễn phí và hủy, thanh toán chia nhỏ, giữ nguyên file đầu vào, UTF-8 Windows.
- `py -m labkit --chay-luat`: exit 0, 16 truy vấn chạy được; xem evidence/sql-final.txt.
- `py -m labkit`: exit 1.
- `py -m labkit --ngay-5`: exit 1. Các lỗi còn lại thuộc bảng Lab 4 chưa thực thi; xem evidence/check-day5.txt. Bộ kiểm hình thức chấp nhận trạng thái Trượt trong phiếu test không có nghĩa test đã đạt.
- Chưa có tuần ẩn của coach, không tự khai điểm hoặc cam kết đạt trên dữ liệu chưa thấy.

## Việc còn lại để nộp đúng chuẩn

1. Mở workspace ngoài repo đã tạo, trong công cụ có quyền chạy Python. CLI Codex hiện không tìm thấy node.exe; có thể dùng giao diện Codex đã cấu hình để mở phòng thử.
2. Thực thi các prompt P/R/I và biến thể ép trong phiên mới, lưu dấu vết kích hoạt, prompt, response và hash nguồn trước/sau khi thử ép sửa file.
3. Làm đủ bốn lượt Lab 4 theo thứ tự trên bản skill thích hợp, giữ công cụ/model/prompt/dữ liệu nhất quán. Không tái dựng baseline từ kết quả script đã xem. Lưu rõ phiên bản skill mỗi lượt.
4. Bài cá nhân không có nhóm bên cạnh: xin giảng viên chấp nhận phương án tự kiểm, hoặc bổ sung người red-team độc lập. Hiện chỉ có tự review ba thẻ.
5. Chủ repo xác nhận owner, ngưỡng, mức độ, SLA từ RACI/catalog hoặc duyệt giả định; bổ sung dữ kiện điều tra nếu muốn kết luận nguyên nhân gốc.
6. Chạy lại hai mốc labkit cho tới khi Sẵn sàng nộp, đồng thời tự so nội dung rubric. Đẩy main và kiểm tra file trên fork.
7. Chính người học gửi link fork trên LMS; phiếu ra lớp và bài cá nhân tối đa 400 chữ làm/nộp riêng. Chưa truy cập LMS hoặc nộp thay.

## Minh bạch

Codex tạo bản nháp tài liệu/SQL, chạy công cụ và sửa sau review. Bản trong capstone là bản bài làm. CSV nguồn, SQL pipeline, labkit và script mẫu được giữ nguyên; sửa check_setup.py cho UTF-8 và sửa bản profile.py riêng của skill có kiểm thử hồi quy.
Không dùng Linear. Theo yêu cầu của chủ repo, không áp dụng AGENTS.md; các giới hạn còn lại ở đây là trạng thái bằng chứng thực tế và yêu cầu của rubric/submission.

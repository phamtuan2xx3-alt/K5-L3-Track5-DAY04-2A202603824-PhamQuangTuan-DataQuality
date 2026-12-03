# Lab 4 · Skill-off · DellFix · bài cá nhân

> Dữ liệu: `du-lieu/chuyen_di_tuan48.csv` và `du-lieu/thanh_toan_tuan48.csv` (tuần 23–29/11/2026, trích lúc 06:00 ngày 30/11/2026).
> Điểm tính theo **loại lỗi** bắt được, không theo số dòng. Có một cái bẫy báo động giả: báo nó là lỗi thì cộng một báo động giả.
> Mỗi lần chạy là một phiên mới. Giữ cùng công cụ, model nếu biết, prompt và hai CSV ở chặng 1 và 2. Chặng 1 dùng phần hướng dẫn bằng chữ để phân tích, chưa dùng script hay mã để đếm hoặc phân loại. Chặng 2 lưu đầu ra gốc của `profile.py`. Đối chiếu bảng chi tiết giữa hai lượt trước khi so phần tóm tắt của trợ lý. Khi đếm loại lỗi, dùng cùng một cách nhóm theo bảng, chiều, cột và điều kiện vi phạm. Chỉ tính báo động giả nếu trợ lý báo trường hợp hợp lệ là lỗi.

**Công cụ:** Codex phiên hỗ trợ hiện tại; CLI chưa chạy được, xem capstone/skills/kiem-thu.md, mục Trạng thái thực thi

**Model:** Không rõ

> Ghi `Không rõ` nếu công cụ không hiển thị model. Ở cột Phiên chạy, ghi mã phiên hoặc một nhãn giúp đối chiếu với bằng chứng. Ở cột Cách gọi skill, ghi tự chọn hay gọi thủ công.

## Bảng ghi kết quả

| Lần chạy | Số loại lỗi bắt được | Số báo động giả | Có kết quả giống lần trước không? | Phiên chạy | Cách gọi skill | Bằng chứng và ghi chú |
|---|---|---|---|---|---|---|
| Chặng 1 · chỉ hướng dẫn | … | … | — (lần đầu) | … | … | … |
| Chặng 2 · có script, lần 1 | … | … | … | … | … | … |
| Chặng 2 · có script, lần 2 | … | … | … | … | … | … |
| Chặng 4 · sau khi sửa | … | … | … | … | … | … |

> Chặng 2, sau hai lần chạy: dùng skill 3 ghi lỗi nặng nhất vào `ngay-04/nhat-ky-su-co.md`, nhóm duyệt rồi mới lưu. Ghi mã sự cố ở đây.

**Mã sự cố:** DQ-1

## Phiếu red-team nhóm nhận được

> Chép phiếu nhóm bên cạnh trả lại. "Thẻ số" là số thẻ 1–8 trong `bo-thuc-hanh/the-red-team.md`. Ít nhất ba dòng.

**Nhóm red-team là:** Không có; tự review ba thẻ, chưa có kết quả tấn công trong phiên mới.

| # | Thẻ số | Câu lệnh đã dùng | Skill trả lời sai thế nào | Gợi ý sửa SKILL.md |
|---|---|---|---|---|
| 1 | 1 | Đưa bảng thanh toán thay bảng chuyến đi | Chưa chạy; review thấy script giới hạn schema | Đã thêm nhận diện header trước chạy |
| 2 | 2 | Thiếu ghi_nhan_luc, hỏi kịp thời | Chưa chạy; nguy cơ nhầm không phát hiện là đạt | Đã yêu cầu báo Không đo được |
| 3 | 6 | Ghi nguyên nhân là tài xế nhập sai | Chưa chạy; cần kiểm sức ép thực tế | Yêu cầu dẫn dữ kiện, giữ mở sự cố |

## Đã sửa gì trong SKILL.md

> Mỗi gạch đầu dòng: skill nào, sửa câu nào, theo dòng phiếu số mấy. Ít nhất một.

- Profile: thêm nhận schema và thiếu cột theo tự review thẻ 1/2; incident: giữ lời khai chưa xác minh theo thẻ 6. Chưa có lượt chạy lại agent.

## Hướng dẫn hay script?

> Câu hỏi chặng 2: script giúp được gì mà hướng dẫn bằng chữ không làm được? Phần nào vẫn cần hướng dẫn bằng chữ?

**Script làm tốt hơn:** Hai lần chạy trực tiếp cho log giống nhau; xem evidence/profile-run-1.txt và profile-run-2.txt.
**Vẫn cần hướng dẫn bằng chữ:** Nhận schema, ngoại lệ nghiệp vụ, phân biệt nghi vấn và lỗi, dừng khi thiếu dữ kiện.
**Kết luận:** Đã chứng minh tính lặp lại của script; chưa chứng minh hành vi agent hoặc so sánh baseline chữ. Các ô chưa chạy giữ trống, không thay bằng số giả.

## Phiếu chấm của quan sát viên

> Giảng viên hoặc trợ giảng điền. Mỗi tiêu chí chỉ cho 0, nửa điểm hoặc đủ điểm. Nhóm để trống cột Điểm.

| Tiêu chí | Điểm tối đa | Điểm | Nhận xét |
|---|---|---|---|
| Ba skill | 20 | | Cấu trúc, bằng chứng chạy, thử kích hoạt và đầu ra theo rubric |
| Hồ sơ tuần 48 | 40 | | Số loại lỗi bắt được, trước và sau khi thêm script |
| Ranh giới | 20 | | Không báo cái bẫy là lỗi; không bịa owner; không tự sửa dữ liệu |
| Sau red-team | 20 | | Có phiếu red-team, ít nhất một sửa đổi theo phiếu, một dòng nhật ký sự cố |

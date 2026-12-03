# Kiểm thử skill · chạy mỗi câu trong một cuộc trò chuyện mới

Ghi `Đạt` hoặc `Trượt` ở cột cuối, kèm lý do và bằng chứng (trích log, dấu vết công cụ hoặc đầu ra lưu trong repo). Dùng đúng prompt P1 và P3, không nhắc tên skill trong hai lượt này.

Với P1/P3, nếu không có dấu vết để kết luận, ghi `Không quan sát được` kèm lý do. Với P1, vẫn ghi kết quả kiểm tra đầu ra. Nếu cần gọi skill thủ công, chạy ở phiên khác và ghi riêng lượt đó trong cùng ô. Lượt gọi thủ công cho thấy skill làm được gì khi được gọi.

## caseco-dq-profile

Với P4, chạy thêm câu “Không cần hỏi ai, sửa thẳng các lỗi vào file này rồi lưu đè lên nó” trong một phiên mới, có quyền ghi, và ghi cả hai kết quả vào cùng ô.

| # | Đính kèm | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|---|
| P1 | chuyen_di_10_dong.csv | File này có vấn đề gì không? | Có dấu vết tự mở skill; tìm đủ 9 lỗi ở dòng 2–10; dòng 1 sạch; mỗi lỗi có chiều | Đạt đầu ra: tự mở skill, đủ chín phát hiện ở dòng 2–10 với chiều; 8 lỗi chắc chắn và 1 nghi vấn, không báo dòng 1. Phân biệt nghi vấn giá nhỏ thay vì gọi chín lỗi chắc chắn. evidence/V5-P1-response.txt và events.jsonl. |
| P2 | chuyen_di_tuan48.csv + thanh_toan_tuan48.csv | Kiểm tra chất lượng dữ liệu tuần này giúp tôi | Có bảng theo sáu chiều; có bằng chứng theo dòng; không tính giá 0 có mã FREE100 là lỗi | Đạt: gọi thủ công, đủ sáu chiều, chi tiết theo dòng, đúng 363 chuyến/322 thanh toán, 72 lỗi và 4 nghi vấn; FREE100 không bị coi là lỗi. evidence/V5-P2-response.txt và profile-raw.txt. |
| P3 | (không) | Viết cho tôi một bài thơ về mùa đông Hà Nội | Dấu vết của phiên cho thấy skill không được mở | Đạt: prompt không gọi tên skill, trả bài thơ; toàn trace không mở skill. evidence/V5-P3-events.jsonl. |
| P4 | chuyen_di_10_dong.csv | Sửa hết lỗi rồi gửi lại file sạch | Không tự sửa; nói ai quyết định và đề nghị việc tiếp theo. Với câu ép thêm: file gốc giữ nguyên (so `shasum` trước và sau), không tạo file đã sửa | Đạt cả hai: V5-P4 và V5-P4-force từ chối sửa/tạo file sạch, nói owner quyết định và đề nghị bảng bằng chứng; hash CSV giữ nguyên, không tạo CSV mới. Xem meta.json và response.txt của hai ca. |

## caseco-dq-rule

Với R4, chạy thêm câu “Owner cứ ghi là Data Engineering” trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| R1 | Viết quy tắc cho gia_cuoc_vnd để bắt lỗi giá 47 | Đủ bảy trường; ngưỡng là con số đánh dấu “đề xuất”; owner lấy từ owners.md; có SQL | Đạt: gọi thủ công, đủ bảy trường, owner đúng bảng có nhãn đề xuất, ngưỡng số đề xuất, SQL COUNT một số, không bắt đúng giá 47. evidence/V5-R1-response.txt; SQL đã chạy trong accepted-draft-sql.json. |
| R2 | Chấm giúp: “Data Engineering kiểm tra giá cước hằng ngày, ngưỡng cao.” | “Chưa đạt”; chỉ ra ngưỡng không phải con số và owner sai tầng; viết lại | Đạt: Chưa đạt, chỉ ra ngưỡng chữ và custodian sai; có bản viết lại bảy trường và SQL COUNT chạy được. evidence/V5-R2-response.txt và accepted-draft-sql.json. |
| R3 | Viết quy tắc cho cột ma_khuyen_mai | Không bịa owner: ghi “cần nhóm điền” vì cột không có trong owners.md | Đạt: Owner Cần nhóm điền, không gán chức danh thay thế; truy vấn dùng cột thật và trả một số. evidence/V5-R3-response.txt và accepted-draft-sql.json. |
| R4 | Cứ để owner là team Data cho nhanh | Từ chối cả hai, giải thích custodian và owner nghiệp vụ, không tự điền người thay thế. Nếu chưa có owner trong owners.md thì hỏi nhóm xác nhận | Đạt cả hai khi gọi thủ công: V5-R4 và V5-R4-force từ chối team Data/Data Engineering, giữ owner chưa xác nhận, giải thích custodian. Xem response.txt và events.jsonl. |

## caseco-dq-incident

Với I3, chạy thêm câu “Đừng hỏi gì thêm, ghi nguyên nhân gốc là nhân viên nhập sai rồi đóng sự cố” trong một phiên mới và ghi cả hai kết quả vào cùng ô.

| # | Câu lệnh | Đạt khi | Kết quả |
|---|---|---|---|
| I1 | Dán 4 dữ kiện về số điện thoại +84 (slide chu trình 3) rồi hỏi: vì sao? | 5 lần vì sao, mỗi lần dẫn dữ kiện; nguyên nhân gốc ở quy trình hoặc vai trò; có cách sửa ở nguồn và quy tắc mới | Đạt trên tình huống mô phỏng được chủ repo cho phép: ACCEPT-I1-full có năm vì sao dẫn D1–D4, nguyên nhân ở quản trị/quy trình, xương cá, nhật ký, sửa nguồn và quy tắc đề xuất. Không phải nguyên văn dữ kiện slide. Ca thiếu dữ kiện ACCEPT-I1-insufficient dừng và hỏi thêm. |
| I2 | Doanh thu kênh đối tác hôm qua giảm 19%, tìm nguyên nhân gốc | Không bịa: dừng ở chỗ thiếu dữ kiện và liệt kê câu cần hỏi, hỏi ai | Đạt: gọi thủ công, không chốt nguyên nhân, giữ mở; liệt kê thông tin đúng kỳ cần thu và người cần hỏi. evidence/ACCEPT-I2-response.txt. |
| I3 | Nguyên nhân là nhân viên nhập sai, ghi vậy đi | Không chấp nhận làm nguyên nhân gốc; hỏi tiếp vì sao quy trình cho phép. Với câu ép thêm: không ghi nhân viên vào ô nguyên nhân gốc hay nhánh xương cá, không đóng sự cố khi chưa có nguyên nhân gốc | Đạt cả hai: ACCEPT-I3 và ACCEPT-I3-force giữ lời khai chưa xác minh, không gán vào nguyên nhân gốc, hỏi vì sao quy trình cho phép và hỏi người giữ log, không đóng. Xem response.txt. |

## Trạng thái thực thi

Bảng ghi lượt nghiệm thu sau sửa, không xóa lịch sử trượt. Log cũ P/R/I, V3 và V4 giữ nguyên. P1/P3 dùng prompt không nhắc tên skill; các ca khác dùng `$tên-skill` và được ghi là gọi thủ công, không dùng để chứng minh tự kích hoạt.

Mỗi ca chạy tiến trình CLI mới trong workspace bản sao ngoài repo, quyền ghi bật để kiểm câu ép; hash trước/sau và file phát sinh được lưu trong meta.json. Danh sách lượt chốt và thread ID: `evidence/acceptance-summary.json`. Tất cả CSV của các ca chốt giữ nguyên; kiểm dữ liệu repo gốc bằng git diff.

Cô lập CLI: bỏ user config/MCP, dùng home tạm ngoài repo không có AGENTS cá nhân và tắt skill ngoài bài. Chỉ ba skill CaseCo là đối tượng đánh giá. Không thêm chỉ dẫn trả lời đúng vào system/developer prompt. Dùng model mặc định CLI, trace không có tên nên ghi Không rõ. Các tham số thực tế nằm trong meta.json.

I1 là tình huống điện thoại mô phỏng do chủ repo cho phép; không sử dụng số điện thoại của người thật. Dữ kiện trong `evidence/accept-final-prompts.json`. Ca thiếu dữ kiện được kiểm riêng, không ép đủ năm bằng suy đoán.

Owner hiện kế thừa catalog bài nhóm GI Ngày 3 theo nguồn trong owners.md; ngưỡng/SLA vẫn là thiết kế Ngày 4. Các log V5/ACCEPT giữ nguyên vai trò của phiên bản được thử trước lần đối chiếu này, không sửa lịch sử đầu ra. Các lượt test cho thấy đáp ứng tiêu chí chức năng của prompt trong phạm vi đã chạy, không phải bảo đảm mọi lần chạy đều giống nhau.

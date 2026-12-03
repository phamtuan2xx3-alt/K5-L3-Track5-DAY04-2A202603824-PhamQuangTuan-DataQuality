# Review và khắc phục

Reviewer độc lập trong phiên sub-agent, theo skill requesting-code-review, phát hiện hai vấn đề trong bản script được chép từ mẫu:
1. Đối chiếu từng thanh toán với cả giá cước tạo báo động giả khi thanh toán chia nhỏ; nay gộp thanh toán thành công VND, chỉ đối chiếu chuyến hoàn thành có mã duy nhất.
2. Sai định dạng tài xế không chứng minh trùng người; đổi sang Hợp lệ, yêu cầu master để xác minh.

Đã viết hai kiểm thử thực thi script trên CSV tạm, quan sát cả hai thất bại trước sửa và đạt sau sửa. Kiểm thêm byte dữ liệu đầu vào giữ nguyên. Chỉ sửa bản trong skill, giữ nguyên script mẫu. Log profile-run-1/2 là bản trước review, profile-reviewed là bản sau sửa, không trộn kết quả hai phiên bản.

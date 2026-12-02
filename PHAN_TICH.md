Phân tích và thiết kế TGDĐ Sales Board CLI

Bảng doanh số tháng của cửa hàng Thế Giới Di Động Quận 7 lưu mỗi nhân viên dưới dạng [mã nhân viên, họ tên, doanh số tháng (triệu đồng)]. Khi khởi động, chương trình gọi make_staff() để lấy bản sao bảng mẫu gồm năm nhân viên từ NV01 đến NV05.

Chức năng 1 – Xem bảng doanh số

Người dùng chọn 1 để xem theo thứ tự trong bảng hoặc chọn 2 để xem theo doanh số giảm dần. Chương trình in mỗi nhân viên trên một dòng gồm số thứ tự, mã, họ tên và doanh số. Nếu doanh số bằng nhau, người đứng trước trong bảng được xếp trước. Trong bảng mẫu, NV02 và NV04 cùng đạt 95 triệu nên NV02 được in trước. Khi bảng rỗng, chương trình in Chưa có nhân viên nào.

Chức năng 2 – Cập nhật nhân viên

Người dùng chọn 1 để cộng doanh số đơn mới. Chương trình hỏi mã nhân viên và số tiền tính theo triệu đồng. Mã được tra cứu sau khi bỏ khoảng trắng ở hai đầu và chuyển sang chữ hoa. Nếu hợp lệ, doanh số mới bằng doanh số hiện tại cộng số tiền vừa nhập. Ví dụ, cộng 25 triệu cho NV05 cho kết quả Đã cập nhật: NV05 | Đỗ Khoa | 85 triệu.

Người dùng chọn 2 để xóa nhân viên nghỉ việc rồi nhập mã. Chương trình xóa nhân viên tương ứng, giữ thứ tự tương đối của những người còn lại và in số người còn trong bảng. Ví dụ, khi xóa NV03 khỏi bảng mẫu, chương trình in Đã xóa NV03 - Lê Phong. Còn 4 nhân viên.

Nếu mã không có trong bảng, chương trình in Lỗi: Không có nhân viên <MÃ>. Nếu số tiền là số 0, số âm, số thập phân hoặc chuỗi không biểu diễn số nguyên dương, chương trình in Lỗi: Doanh số phải là số nguyên dương. Bảng giữ nguyên trong cả hai trường hợp.

Chức năng 3 – Cao nhất và thấp nhất

Người dùng chọn mục 3 ở menu chính. Chương trình in hai dòng bắt đầu bằng Cao nhất: và Thấp nhất:, kèm thông tin nhân viên tương ứng. Trong bảng mẫu, NV03 cao nhất với 150 triệu và NV05 thấp nhất với 60 triệu. Nếu nhiều người cùng mức cao nhất hoặc cùng mức thấp nhất, chương trình lấy người đứng trước trong bảng. Nếu bảng chỉ có một người thì cả hai dòng hiển thị người đó. Khi bảng rỗng, chương trình in Chưa có nhân viên nào.

Chức năng 4 – Thống kê

Khi chọn 1, người dùng nhập ngưỡng KPI là số nguyên dương. Chương trình đếm những người có doanh số lớn hơn hoặc bằng ngưỡng. Chẳng hạn, ngưỡng 100 triệu cho kết quả Đạt KPI 100 triệu: 2/5 nhân viên. Nếu ngưỡng sai, chương trình in Lỗi: Ngưỡng KPI phải là số nguyên dương.

Khi chọn 2, chương trình lấy tổng doanh số chia cho số nhân viên rồi in kết quả với một chữ số thập phân và dấu phẩy. Với bảng mẫu, chương trình in Doanh số trung bình: 104,0 triệu. Khi bảng rỗng, chương trình in Chưa có nhân viên nào. trước khi hỏi lựa chọn thống kê.

Chức năng 5 – Thoát

Khi người dùng chọn mục 5 ở menu chính, chương trình in Đã chốt bảng doanh số. Tạm biệt! rồi kết thúc.

Luồng chương trình

Chương trình tạo bảng mẫu rồi lặp việc hiển thị menu chính và đọc lựa chọn. Tùy chức năng, chương trình đọc lựa chọn ở menu phụ hoặc dữ liệu cần xử lý. Các hàm trong doanh_so.py nhận dữ liệu qua tham số và trả kết quả hoặc báo ValueError. main.py nhận dữ liệu từ bàn phím, gọi hàm nghiệp vụ rồi in kết quả hoặc thông báo lỗi.

Nếu người dùng nhập sai ở menu phụ, chương trình in Lựa chọn không hợp lệ. Nếu nhập sai ở menu chính, chương trình in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. Sau mỗi thao tác hoặc lỗi, chương trình quay lại menu chính cho đến khi người dùng chọn thoát.

Xếp hạng doanh số

sort() sắp xếp trực tiếp danh sách được gọi, nên gọi staff.sort() sẽ thay đổi thứ tự của bảng chấm công. Có thể tạo bản sao rồi gọi sort() trên bản sao, nhưng bản sao vẫn cần O(n) bộ nhớ để lưu n tham chiếu. sorted() tạo ngay một danh sách mới, dùng O(n) bộ nhớ phụ và giữ nguyên thứ tự của bảng gốc. Cả hai cách sắp xếp của Python đều ổn định và có thể cần O(n) bộ nhớ tạm trong trường hợp xấu nhất.

Bài này dùng sorted() với khóa là doanh số và reverse=True để xếp giảm dần. Tính ổn định giữ nguyên thứ tự của các nhân viên bằng doanh số. Thời gian xấu nhất để xếp hạng n nhân viên là O(n log n).

Tìm cao nhất và thấp nhất trong một lượt

Lấy nhân viên đầu tiên làm cả người cao nhất và thấp nhất ban đầu. Duyệt các nhân viên còn lại đúng một lần. Nếu doanh số đang xét lớn hơn mức cao nhất thì cập nhật người cao nhất. Nếu nhỏ hơn mức thấp nhất thì cập nhật người thấp nhất. Khi bằng nhau, giữ người đã gặp trước.

Với n nhân viên, thuật toán thực hiện hai phép so sánh doanh số cho mỗi nhân viên sau người đầu tiên. Thời gian là O(n) và bộ nhớ phụ là O(1) vì chỉ giữ hai tham chiếu kết quả, một biến duyệt và các biến tạm. Cách sắp xếp rồi lấy hai đầu có thời gian xấu nhất O(n log n) và cần O(n) bộ nhớ phụ nếu tạo bảng xếp hạng riêng. Nếu có nhiều người cùng mức cao nhất hoặc thấp nhất, còn phải chọn đúng người xuất hiện trước trong bảng gốc.

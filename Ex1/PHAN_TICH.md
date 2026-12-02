# Phân tích và thiết kế Vietjet Check-in CLI

## 1. Dữ liệu và luồng chương trình

Mỗi hành khách có dạng `[mã đặt chỗ, họ tên, hành lý ký gửi (kg)]`. Danh sách được duy trì tăng dần theo mã. `main()` tạo bản sao dữ liệu mẫu, lặp menu chính cho đến khi chọn 5; mỗi lựa chọn gọi một hàm menu hoặc nghiệp vụ tương ứng. Lỗi đầu vào được bắt tại menu và in ra, sau đó vòng lặp tiếp tục.

| Chức năng | Input | Output bình thường | Bẫy và xử lý |
|---|---|---|---|
| Xem danh sách | Cách xem; nếu cần, `k` | Các dòng hành khách; xem toàn bộ thêm `Tổng: n hành khách` | `k` không phải số nguyên dương: `Lỗi: Số hành khách phải là số nguyên dương`; menu phụ sai: `Lựa chọn không hợp lệ.` |
| Check-in | Mã, họ tên, kg | Chèn đúng vị trí, báo vị trí `i/n` | Mã sai định dạng, trùng mã, tên trống, kg không phải số nguyên 0–40 đều báo đúng lỗi; danh sách không đổi |
| Tra cứu | Cách tìm, mã | Hành khách hoặc `không có mã`, kèm số so sánh | Mã sai định dạng báo lỗi; menu phụ sai báo `Lựa chọn không hợp lệ.` |
| Thống kê | Không có | Tổng kg và số người vượt 20 kg | Danh sách rỗng cho kết quả 0, 0 |
| Thoát | Không có | Lời chào kết thúc | Dừng vòng lặp |

Mã được chuẩn hóa bằng cách bỏ khoảng trắng đầu/cuối và đổi sang in hoa, rồi kiểm tra mẫu đúng hai chữ cái và ba chữ số. Khi check-in, chương trình kiểm tra toàn bộ dữ liệu trước khi `insert`, nên dữ liệu sai không làm đổi danh sách.

## 2. Tìm kiếm và số lần so sánh

Với 6 mã mẫu `AB123, BK207, CK310, DN452, HV518, QT609`, mỗi phần tử được xét tính là một lần so sánh mã:

| Mã cần tìm | Tìm tuần tự | Tìm có dừng sớm | Giải thích |
|---|---:|---:|---|
| `DN452` | 4 | 4 | Gặp đúng ở phần tử thứ 4 |
| `CA000` | 6 | 3 | Phần tử thứ 3 là `CK310` lớn hơn nên dừng |
| `AA000` | 6 | 1 | Phần tử đầu `AB123` đã lớn hơn nên dừng |
| `ZZ999` | 6 | 6 | Mã lớn hơn tất cả, phải đi hết danh sách |

Tìm có dừng sớm có lợi khi mã không tồn tại và vị trí chèn của mã nằm trước phần tử lớn hơn nó. Khi mã ở xa cuối danh sách, mã lớn hơn mọi phần tử, hoặc mã tồn tại, số bước có thể bằng tìm tuần tự. Cả hai cách có độ phức tạp xấu nhất `O(n)`; tìm có dừng sớm chỉ cải thiện trường hợp cụ thể, không đổi bậc xấu nhất.

## 3. Check-in và bộ nhớ

Để chèn một hành khách, chương trình duyệt từ đầu để tìm vị trí đầu tiên có mã không nhỏ hơn mã mới: tối đa `n` bước tìm vị trí. Chèn vào list tại vị trí đó có thể phải dịch tối đa `n` phần tử, nên tổng thời gian vẫn `O(n)` và trường hợp xấu nhất có khoảng `2n` thao tác dịch/duyệt, tức tuyến tính theo `n`. Chèn đầu và cuối vẫn giữ đúng thứ tự.

Thống kê hành lý chỉ duyệt danh sách một lần, giữ hai biến số nguyên `total_kg` và `over_limit`, không tạo list trung gian. Vì vậy bộ nhớ phụ là `O(1)`.

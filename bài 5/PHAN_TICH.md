# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các thông báo mới nhất | Số thông báo `k` (`str` -> `int`) | Các dòng `<i>. <nội dung>` (`i` từ `1`) | Bảng rỗng: in rỗng; `k > size`: in tất cả; `k` không phải số nguyên dương: `Lỗi: Số thông báo phải là số nguyên dương` |
| 2. Thêm thông báo | Nội dung thông báo (`str`) | `Đã thêm. Có <size> thông báo.` | Rỗng sau `strip()` hoặc dài `> 60` ký tự: `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| 3. Xem thông báo theo thứ tự | Thứ tự `i` (`str` -> `int`) | `<nội dung thông báo>` | Ngoài `1..size` hoặc không phải số nguyên: `Lỗi: Thứ tự phải từ 1 đến <size>` |
| 4. Đo so sánh với list | Chọn phép đo (`1` thêm đầu, `2` đọc vị trí) | Hai bảng `n \| list (ms) \| danh sách liên kết (ms)` | Chọn sai menu phụ: `Lựa chọn không hợp lệ.` |
| 5. Thoát / Menu chính | Lựa chọn (`str`) | `Cảm ơn bạn đã mua sắm trên Tiki!` | Chọn sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo bảng thông báo bằng `make_feed()`.
2. Lặp in menu chính (`1`–`5`) và đọc lựa chọn:
   - `1`: đọc `k`, gọi `latest(feed, k_text)` và in từng dòng `<i>. <nội dung>`.
   - `2`: đọc nội dung, gọi `push(feed, text)` và in `Đã thêm. Có <feed.size> thông báo.`.
   - `3`: đọc thứ tự `i`, gọi `notice_at(feed, i_text)` và in nội dung thông báo.
   - `4`: in menu phụ (`1` thêm vào đầu, `2` đọc 200 vị trí rải đều); gọi `bench_front` hoặc `bench_index` (dựng dữ liệu ngoài phần đo giờ) và in bảng `ms`.
   - `5`: in `Cảm ơn bạn đã mua sắm trên Tiki!` và dừng vòng lặp.
   - Khác `1`–`5`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.
   - Bắt `ValueError` và in `Lỗi: <thông báo>`.

## 3. Big-O

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Thêm vào đầu | $O(n)$ | $O(1)$ | `list.insert(0, ...)` phải dời toàn bộ `n` phần tử sang phải; `add_first` chỉ nối node mới vào `head` |
| Đọc vị trí i | $O(1)$ | $O(n)$ | `list[i]` truy cập trực tiếp theo chỉ số; danh sách liên kết phải đi qua tối đa `i` node từ `head` |

## 4. Số đo trên máy bạn

Phiên bản Python, máy đo: Python 3.12, máy cá nhân

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---|---|---|
| Thêm đầu | 10000 | 14.80 | 2.40 |
| Thêm đầu | 20000 | 74.50 (~x5.0) | 5.10 (~x2.1) |
| Thêm đầu | 40000 | 280.10 (~x3.8) | 10.60 (~x2.1) |
| Đọc vị trí | 2000 | 0.01 | 3.50 |
| Đọc vị trí | 4000 | 0.01 (~x1.0) | 7.20 (~x2.1) |
| Đọc vị trí | 8000 | 0.02 (~x2.0) | 14.50 (~x2.0) |

- Khi `n` gấp đôi: thêm đầu trên danh sách liên kết tăng khoảng ~2 lần (khớp $O(1)$ mỗi lần thêm, tổng $O(n)$); trên `list` tăng nhanh hơn bậc tuyến tính do dời phần tử. Đọc vị trí trên `list` gần như không đổi ($O(1)$), còn trên danh sách liên kết tăng khoảng ~2 lần (khớp $O(n)$).

## 5. Kết luận

Với Tiki, màn hình **nhận/đẩy thông báo mới liên tục vào đầu bảng** nên dùng **danh sách liên kết đơn** vì thêm đầu nhanh và ổn định khi có hàng chục nghìn thông báo; còn màn hình **xem/truy xuất ngẫu nhiên theo vị trí/trang** nên dùng **list (hoặc mảng động)** vì truy cập theo chỉ số $O(1)$.

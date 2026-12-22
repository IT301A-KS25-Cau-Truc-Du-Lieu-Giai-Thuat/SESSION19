# Đề xuất và phân tích giải pháp: giá trung vị hai kênh

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `median_v1(a, b)` | Hai list số (`int`/`float`), mỗi list đã xếp tăng dần | Một số là giá trung vị | Một list rỗng: lấy trung vị của list còn lại; cả hai rỗng: `None`; không sửa hai list |
| `median_v2(a, b)` | Giống `median_v1` | Cùng kết quả với `median_v1` | Xử lý list rỗng, kênh hết sớm và tổng chẵn/lẻ; cả hai rỗng: `None`; không sửa dữ liệu |
| `median_line(a, b)` | Hai list số đã xếp tăng dần | Chuỗi `Giá trung vị: ... nghìn` | Cả hai rỗng: `Không có dữ liệu giá`; số nguyên không có `.0`, số lẻ có một chữ số thập phân |

**Quy ước:** `n = len(a)`, `m = len(b)`. Tổng số vé là `N = n + m`. Với N lẻ, lấy phần tử ở vị trí `N // 2`; với N chẵn, lấy trung bình hai phần tử ở vị trí `N // 2 - 1` và `N // 2`. Các vị trí được tính từ 0.

## 2. Giải pháp 1: gộp toàn bộ hai list

**Ý tưởng:** Dùng hai con trỏ `i`, `j` để so sánh phần tử hiện tại của hai list. Phần tử nhỏ hơn được đưa vào list mới `merged`; khi một bên hết, đưa các phần tử còn lại của bên kia vào. Vì hai list ban đầu đã tăng dần nên list gộp cũng tăng dần.

**Minh họa với ví dụ 4 + 4 vé:**

- `a = [250, 260, 290, 310]`
- `b = [240, 275, 280, 300]`
- Sau khi gộp: `[240, 250, 260, 275, 280, 290, 300, 310]`
- Có 8 vé, hai giá giữa là 275 và 280. Trung vị = `(275 + 280) / 2 = 277.5`.

**Giải thuật:**

- B1: Tạo `i = 0`, `j = 0`, list rỗng `merged`.
- B2: Khi cả hai list còn phần tử, so sánh `a[i]` và `b[j]`.
- B3: Đưa phần tử nhỏ hơn vào `merged`, tăng con trỏ tương ứng.
- B4: Đưa phần còn lại của list chưa hết vào `merged`.
- B5: Nếu tổng phần tử bằng 0 thì trả `None`.
- B6: Nếu tổng lẻ, trả phần tử giữa; nếu tổng chẵn, trả trung bình hai phần tử giữa.

**Độ phức tạp:** Thời gian `O(n + m)` vì mỗi phần tử được đưa vào list gộp đúng một lần. Bộ nhớ phụ `O(n + m)` vì tạo list `merged` chứa toàn bộ phần tử.

## 3. Giải pháp 2: chỉ duyệt đến giữa

**Ý tưởng:** Không cần tạo ra toàn bộ list gộp vì chỉ cần một hoặc hai phần tử ở giữa. Dùng hai con trỏ như giải pháp 1 nhưng chỉ lấy `N // 2 + 1` phần tử đầu tiên; lưu phần tử vừa lấy và phần tử lấy ngay trước nó.

**Minh họa với ví dụ 4 + 4 vé:**

- Ban đầu `i = 0`, `j = 0`.
- Chỉ lấy 5 phần tử đầu của thứ tự gộp: `240, 250, 260, 275, 280`.
- Phần tử thứ 4 (vị trí 3) là 275; phần tử thứ 5 (vị trí 4) là 280.
- Trung vị = `(275 + 280) / 2 = 277.5`.

**Giải thuật:**

- B1: Tính `N = len(a) + len(b)`. Nếu `N = 0`, trả `None`.
- B2: Đặt `i = 0`, `j = 0`, `previous = None`, `current = None`.
- B3: Lặp đúng `N // 2 + 1` lần để lấy các phần tử từ nhỏ đến lớn.
- B4: Mỗi lượt, lưu `current` cũ vào `previous`; so sánh `a[i]` và `b[j]` nếu cả hai bên còn phần tử.
- B5: Nếu một bên đã hết, lấy trực tiếp phần tử từ bên còn lại.
- B6: Nếu `N` lẻ, trả `current`; nếu `N` chẵn, trả `(previous + current) / 2`.

**Độ phức tạp:** Thời gian `O(n + m)` trong trường hợp xấu nhất, nhưng thực tế chỉ duyệt `N // 2 + 1` phần tử. Bộ nhớ phụ `O(1)` vì chỉ dùng con trỏ và hai biến lưu giá trị giữa, không tạo list mới.

## 4. Số phép so sánh, bộ nhớ và số đo

Số phép so sánh dưới đây là số lần so sánh giá trị `a[i] <= b[j]` khi cả hai list còn phần tử. Số đếm phụ thuộc dữ liệu cụ thể và thứ tự phần tử; bảng là kết quả đo trên dữ liệu ngẫu nhiên đã sắp xếp, dùng seed cố định để có thể tái lập.

- Giải pháp 1: tối đa `n + m - 1` phép so sánh; bộ nhớ phụ `O(n + m)`.
- Giải pháp 2: tối đa `N // 2 + 1` phép so sánh; bộ nhớ phụ `O(1)`. Đây là cận trên; nếu một bên hết sớm thì các lượt còn lại không cần so sánh hai giá trị.

| n = m | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms/lần) | Giải pháp 2 (ms/lần) |
|---|---:|---:|---:|---:|
| 1.000 | 1.999 | 1.001 | 0.273 | 0.128 |
| 2.000 | 3.998 | 2.001 | 0.603 | 0.341 |
| 4.000 | 7.998 | 4.001 | 1.286 | 0.665 |

**Cách đo:** Đếm bằng biến đếm đặt ngay tại phép so sánh hai giá trị. Thời gian đo bằng `timeit`, mỗi kích thước chạy 100 lần và lấy thời gian trung bình một lần gọi. Hai list được tạo ngẫu nhiên có seed cố định rồi sắp xếp trước khi đo; thao tác tạo dữ liệu không nằm trong thời gian đo.

**Môi trường đo:** Python 3.13.5; Linux x86_64 (glibc 2.41), môi trường chạy của phiên thực hiện bài. Thời gian có thể khác trên máy cá nhân.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1: gộp toàn bộ | Giải pháp 2: duyệt đến giữa |
|---|---|---|
| Thời gian | `O(n + m)`, xử lý toàn bộ phần tử; hằng số thao tác lớn hơn | `O(n + m)` ở trường hợp xấu nhất; thường chỉ duyệt khoảng một nửa số phần tử |
| Bộ nhớ phụ (Big-O) | `O(n + m)` do tạo list gộp | `O(1)` do chỉ lưu con trỏ và hai giá trị |
| Kết quả đo | Chậm hơn trong cả ba kích thước đo | Nhanh hơn trong cả ba kích thước đo |
| Dễ đọc, dễ bảo trì | Dễ hiểu vì có list gộp hoàn chỉnh để kiểm tra | Cần theo dõi `previous` và `current`, nhưng vẫn ngắn gọn |
| Phù hợp bối cảnh | Hợp khi cần sử dụng cả danh sách đã gộp cho báo cáo khác | Hợp hơn khi chỉ cần trung vị và phải tính lại nhiều lần |

## 6. Lựa chọn và lý do

Chọn **giải pháp 2 (`median_v2`)** cho `median_line`.

Lý do: phòng định giá chỉ cần giá trung vị, không cần danh sách đã gộp. Giải pháp 2 không tạo list phụ, chỉ duyệt tới vị trí giữa nên giảm số lần so sánh và tiết kiệm bộ nhớ. Kết quả đo cũng cho thấy giải pháp 2 nhanh hơn ở cả ba kích thước thử nghiệm. Giải pháp 1 vẫn phù hợp nếu một chức năng khác cần toàn bộ danh sách giá đã gộp để xuất báo cáo hoặc xử lý tiếp.

## 7. Chạy tay ví dụ 4 + 4 vé

Dữ liệu:

- `a = [250, 260, 290, 310]`
- `b = [240, 275, 280, 300]`
- Tổng 8 phần tử, cần hai phần tử ở vị trí 3 và 4.

### Giải pháp 1: gộp toàn bộ

| Bước | i trước | j trước | So sánh | Giá lấy | merged sau bước |
|---:|---:|---:|---|---:|---|
| 1 | 0 | 0 | 250 và 240 | 240 từ b | [240] |
| 2 | 0 | 1 | 250 và 275 | 250 từ a | [240, 250] |
| 3 | 1 | 1 | 260 và 275 | 260 từ a | [240, 250, 260] |
| 4 | 2 | 1 | 290 và 275 | 275 từ b | [240, 250, 260, 275] |
| 5 | 2 | 2 | 290 và 280 | 280 từ b | [240, 250, 260, 275, 280] |
| 6 | 2 | 3 | 290 và 300 | 290 từ a | [240, 250, 260, 275, 280, 290] |
| 7 | 3 | 3 | 310 và 300 | 300 từ b | [240, 250, 260, 275, 280, 290, 300] |
| 8 | 3 | 4 | b đã hết | 310 từ a | [240, 250, 260, 275, 280, 290, 300, 310] |

Hai giá giữa là 275 và 280, kết quả `277.5`.

### Giải pháp 2: chỉ duyệt đến giữa

Chỉ cần lấy `8 // 2 + 1 = 5` phần tử đầu tiên.

| Bước | i trước | j trước | So sánh / tình trạng | Giá lấy | previous | current |
|---:|---:|---:|---|---:|---:|---:|
| 1 | 0 | 0 | 250 và 240 | 240 từ b | — | 240 |
| 2 | 0 | 1 | 250 và 275 | 250 từ a | 240 | 250 |
| 3 | 1 | 1 | 260 và 275 | 260 từ a | 250 | 260 |
| 4 | 2 | 1 | 290 và 275 | 275 từ b | 260 | 275 |
| 5 | 2 | 2 | 290 và 280 | 280 từ b | 275 | 280 |

Dừng sau bước 5 vì đã lấy đủ hai giá giữa. Kết quả `(275 + 280) / 2 = 277.5`.

# PHÂN TÍCH – Bài 9: Sắp xếp kết quả tìm chuyến FUTA

## 1. Phân tích Input/Output

### `normalize(text)`
- **Input:** `text` là chuỗi.
- **Output:** chuỗi đã bỏ khoảng trắng ở hai đầu và chuyển thành chữ thường.
- Ví dụ: `"  Giờ Sớm "` → `"giờ sớm"`.

### `merge_sort_by(items, key)`
- **Input:** `items` là list; `key` là hàm nhận một phần tử và trả về khóa có thể so sánh.
- **Output:** một list mới được xếp tăng theo `key`; không thay đổi list đầu vào.
- List rỗng trả `[]`; list một phần tử trả một list mới chứa phần tử đó.
- Các phần tử có khóa bằng nhau giữ nguyên thứ tự ban đầu.

### `sort_trips(trips, criterion)`
- **Input:** `trips` là list các tuple `(mã, giờ, giá, đánh giá)`; `criterion` là chuỗi tiêu chí.
- **Output:** list mới theo tiêu chí hợp lệ; nếu sai trả chuỗi `Tiêu chí không hợp lệ: <tiêu chí đã chuẩn hóa>`.
- `giá tăng`: khóa là cột 2, tăng dần.
- `giờ sớm`: khóa là cột 1, tăng dần. Giờ dạng `HH:MM` có thể so sánh theo chuỗi vì cùng định dạng 24 giờ hai chữ số.
- `đánh giá cao`: khóa là số đối của cột 3, tức `-điểm`, để điểm cao đứng trước mà không đảo kết quả.

### `summary(trips, criterion)`
- **Input:** list chuyến và chuỗi tiêu chí.
- **Output:** `<tiêu chí chuẩn hóa>: <các mã chuyến>`; trả nguyên thông báo lỗi nếu tiêu chí sai; trả `Không có chuyến` nếu list rỗng.
- Với list rỗng, tiêu chí vẫn được kiểm tra trước: tiêu chí sai vẫn trả thông báo lỗi.

## 2. Giải thuật Merge sort

1. Nếu list có không quá một phần tử, trả về bản sao của list.
2. Tìm vị trí giữa `middle = len(items) // 2`.
3. Chia list thành nửa trái và nửa phải.
4. Gọi đệ quy Merge sort cho nửa trái.
5. Gọi đệ quy Merge sort cho nửa phải.
6. Trộn hai nửa đã có thứ tự: so sánh khóa ở đầu mỗi nửa, lấy phần tử nhỏ hơn đưa vào list kết quả.
7. Khi một nửa hết, nối lần lượt phần còn lại của nửa kia.
8. Trả về list kết quả mới.

**Dòng bảo đảm ổn định:** điều kiện `key(left[left_index]) <= key(right[right_index])`. Khi hai khóa bằng nhau, lấy phần tử bên trái trước. Do nửa trái chứa các phần tử đứng trước trong list ban đầu, thứ tự gốc được bảo toàn.

### Lưu đồ dạng chữ

```text
Bắt đầu
   |
Nhận items, key
   |
len(items) <= 1 ?
   | Có                  | Không
Trả bản sao         Chia đôi items
                         |
                Sort đệ quy nửa trái
                         |
                Sort đệ quy nửa phải
                         |
                Trộn hai nửa đã sort
                (bằng nhau lấy bên trái)
                         |
                    Trả list mới
                         |
                       Kết thúc
```

## 3. Xử lý tiêu chí giảm nhưng vẫn ổn định

Có hai cách thường gặp:

- **Đổi dấu khóa:** với điểm đánh giá, dùng `-trip[3]` rồi vẫn Merge sort tăng dần. Ví dụ `4.9 → -4.9`, `4.8 → -4.8`, `4.6 → -4.6`; khóa nhỏ hơn tương ứng điểm lớn hơn. Các chuyến cùng điểm vẫn có khóa bằng nhau, nên quy tắc lấy bên trái khi bằng nhau giữ nguyên thứ tự mở bán.
- **Xếp tăng rồi đảo list:** không phù hợp vì đảo toàn bộ list làm đảo cả nhóm bằng nhau.

Chạy tay với ba chuyến cùng 4.6 điểm theo thứ tự mở bán:
`FT105(4.6), FT103(4.6), FT110(4.6)`.
Đổi dấu cho cả ba được `-4.6`; khi trộn, các khóa bằng nhau nên lấy bên trái trước. Kết quả vẫn là `FT105, FT103, FT110`.
Nếu đảo list sau khi xếp tăng, nhóm này thành `FT110, FT103, FT105`, sai yêu cầu ổn định.

## 4. Cây chia và các lần trộn – sáu chuyến theo giá tăng

Dữ liệu ban đầu:
`FT105(290), FT101(250), FT108(290), FT103(250), FT102(310), FT110(275)`.

### Cây chia

```text
                         [105, 101, 108, 103, 102, 110]
                         /                            \
              [105, 101, 108]                    [103, 102, 110]
                /          \                       /          \
           [105]         [101, 108]             [103]        [102, 110]
                         /       \                           /       \
                      [101]     [108]                      [102]     [110]
```

### Trộn từ dưới lên

1. `[FT101]` và `[FT108]` → `[FT101, FT108]` (250 trước 290).
2. `[FT105]` trộn với kết quả trên → `[FT101, FT108, FT105]`.
3. `[FT102]` và `[FT110]` → `[FT110, FT102]` (275 trước 310).
4. `[FT103]` trộn với kết quả trên → `[FT103, FT110, FT102]`.
5. Trộn hai nửa:
   `[FT101, FT108, FT105]` + `[FT103, FT110, FT102]`
   → `[FT101, FT103, FT110, FT105, FT108, FT102]`.
   Hai chuyến giá 250 giữ thứ tự FT101 trước FT103; hai chuyến giá 290 giữ thứ tự FT105 trước FT108.

## 5. Bộ dữ liệu kiểm thử

| # | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|---|
| 1 | Sáu chuyến mẫu, tiêu chí `giá tăng` | `giá tăng: FT101, FT103, FT110, FT105, FT108, FT102` | `giá tăng: FT101, FT103, FT110, FT105, FT108, FT102` |
| 2 | Sáu chuyến mẫu, tiêu chí `  Giờ Sớm ` | `giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105` | `giờ sớm: FT101, FT108, FT102, FT103, FT110, FT105` |
| 3 | Sáu chuyến mẫu, tiêu chí `đánh giá cao` | `đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110` | `đánh giá cao: FT108, FT101, FT102, FT105, FT103, FT110` |
| 4 | Sáu chuyến mẫu, tiêu chí `mới nhất` | `Tiêu chí không hợp lệ: mới nhất` | `Tiêu chí không hợp lệ: mới nhất` |
| 5 | List rỗng, tiêu chí `giá tăng` | `Không có chuyến` | `Không có chuyến` |
| 6 | Một chuyến `[(FT200, 08:00, 200, 4.5)]`, tiêu chí `giá tăng` | List mới chứa đúng FT200; list gốc không đổi | List mới chứa đúng FT200; list gốc không đổi |

**Kiểm tra ổn định riêng:** ba chuyến có điểm 4.6 là FT105, FT103, FT110. Khi sắp xếp `đánh giá cao`, chúng vẫn xuất hiện theo đúng thứ tự này. Với giá 290, FT105 vẫn đứng trước FT108.

**Kiểm tra không sửa dữ liệu:** sau mỗi lần gọi, list gốc vẫn là `FT105, FT101, FT108, FT103, FT102, FT110`.

## 6. Độ phức tạp

- Mỗi tầng đệ quy chia đôi dữ liệu, có khoảng `log₂(n)` tầng.
- Ở mỗi tầng, tổng số phần tử được trộn là `n`, nên thời gian là **O(n log n)** trong trường hợp tốt, trung bình và xấu.
- Bộ nhớ phụ là **O(n)** cho các list con và list kết quả khi trộn; ngăn xếp đệ quy là **O(log n)**.
- Với `n = 20.000`, `log₂(20.000) ≈ 14,29`; ước lượng khoảng `20.000 × 14,29 ≈ 285.800` phép so sánh ở mức xấp xỉ.
- Insertion sort ở trường hợp xấu nhất cần `n(n-1)/2 = 20.000 × 19.999 / 2 = 199.990.000` phép so sánh, tăng theo **O(n²)**. Merge sort giảm đáng kể số phép so sánh cho dữ liệu lớn.

## 7. Cách chạy

```bash
python bo_sap_xep.py
pytest -q
```

Chương trình mẫu in đúng thứ tự yêu cầu. Bộ hàm không gọi `sort()`, `sorted()`, `reverse()` hoặc `[::-1]`.

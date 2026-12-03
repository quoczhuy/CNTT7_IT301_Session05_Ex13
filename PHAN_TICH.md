# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `busiest_window_v1(trips, k)` | - `trips`: `list[int]` (số chuyến từng giờ, không bị sửa)<br>- `k`: `int` (độ dài khung giờ) | `tuple[int, int]`: `(giờ_bắt_đầu, tổng_chuyến)` của khung `k` giờ liên tiếp lớn nhất | - **Bẫy 1 (hai khung bằng nhau)**: chọn khung có `giờ_bắt_đầu` nhỏ hơn<br>- **Bẫy 2 (`k == len(trips)`)**: `(0, sum(trips))`<br>- **Bẫy 3 (`k <= 0`, `k > len(trips)`, `trips = []`)**: `None`<br>- **Bẫy 4**: giữ nguyên `trips`<br>- **Bẫy 5 (175.200 giờ, `k = 1.000`)**: đúng kết quả nhưng chậm (~3,5 giây) |
| `busiest_window_v2(trips, k)` | - `trips`: `list[int]` (không bị sửa)<br>- `k`: `int` | `tuple[int, int]`: `(giờ_bắt_đầu, tổng_chuyến)` giống hệt `busiest_window_v1` | - **Bẫy 1, 2, 3, 4**: giống `busiest_window_v1`<br>- **Bẫy 5 (175.200 giờ, `k = 1.000`)**: chạy trong vài mili-giây (< 2 giây) |
| `window_message(trips, k)` | - `trips`: `list[int]`<br>- `k`: `int` | `str`: `"Cao điểm <k> giờ: từ giờ thứ <start> đến giờ thứ <start + k - 1>, <total> chuyến."` | - **Bẫy 3 (`k <= 0`)**: `"Độ dài khung giờ phải lớn hơn 0."`<br>- **Bẫy 3 (`len(trips) < k`)**: `"Chưa đủ dữ liệu: cần ít nhất <k> giờ."`<br>- **Bẫy 5**: trả thông báo dưới 2 giây |

## 2. Giải pháp 1

Ý tưởng:
Duyệt mọi giờ bắt đầu `start` từ `0` đến `len(trips) - k`. Tại mỗi `start`, dùng một vòng lặp con cộng lại toàn bộ `k` phần tử liên tiếp `trips[start .. start + k - 1]` để tính tổng khung đó, rồi so sánh với tổng lớn nhất hiện tại (chỉ cập nhật khi `window_sum > best_sum` để giữ khung sớm hơn khi bằng nhau).

Minh họa trên ví dụ ở mục 1 (`k = 3` trên mảng 24 giờ `day`):
- `start = 0`: `12 + 8 + 5 = 25` → `best = (0, 25)`
- `start = 1`: `8 + 5 + 4 = 17` (`17 <= 25`, giữ `(0, 25)`)
- ...
- `start = 16`: `47 + 66 + 58 = 171` → `best = (16, 171)`
- `start = 17..21`: tổng đều `< 171` → kết quả `(16, 171)`.

Mã giả:

```text
HÀM busiest_window_v1(trips, k):
    n <- len(trips)
    NẾU k <= 0 HOẶC k > n: TRẢ VỀ None
    best_start <- 0; best_sum <- -1
    VỚI start TỪ 0 ĐẾN n - k:
        window_sum <- 0
        VỚI offset TỪ 0 ĐẾN k - 1:
            window_sum <- window_sum + trips[start + offset]
        NẾU start == 0 HOẶC window_sum > best_sum:
            best_sum <- window_sum
            best_start <- start
    TRẢ VỀ (best_start, best_sum)
```

## 3. Giải pháp 2

Ý tưởng:
Dùng kỹ thuật **cửa sổ trượt (Sliding Window)**: tính tổng của khung `k` giờ đầu tiên (`0` đến `k - 1`) một lần duy nhất. Khi trượt khung sang phải 1 giờ (từ `start - 1` sang `start`), chỉ cần lấy tổng cũ trừ đi phần tử vừa rời khung (`trips[start - 1]`) và cộng thêm phần tử vừa đi vào khung (`trips[start + k - 1]`), nhờ đó mỗi bước chỉ tốn 2 phép tính thay vì `k` phép cộng.

Minh họa trên ví dụ ở mục 1 (`k = 3`):
- Khung đầu (`start = 0`): `window_sum = 12 + 8 + 5 = 25` → `best = (0, 25)`.
- Trượt `start = 1`: `window_sum = 25 - 12 + 4 = 17`.
- ...
- Trượt `start = 16`: `window_sum = window_sum(15) - 31 + 58 = 144 - 31 + 58 = 171` → `best = (16, 171)`.
- Các bước `17..21` đều nhỏ hơn `171` → trả về `(16, 171)`.

Mã giả:

```text
HÀM busiest_window_v2(trips, k):
    n <- len(trips)
    NẾU k <= 0 HOẶC k > n: TRẢ VỀ None
    window_sum <- tổng trips[0..k-1]
    best_start <- 0; best_sum <- window_sum
    VỚI start TỪ 1 ĐẾN n - k:
        window_sum <- window_sum - trips[start - 1] + trips[start + k - 1]
        NẾU window_sum > best_sum:
            best_sum <- window_sum
            best_start <- start
    TRẢ VỀ (best_start, best_sum)
```

## 4. Đo thời gian và số thao tác

Số thao tác: GP1 đếm số phép cộng `(n - k + 1) * k`; GP2 đếm số phép cộng/trừ `k + 2 * (n - k)`.

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| `n = 20.000, k = 100` | 0.035586 | 0.000824 | 1.990.100 | 39.900 |
| `n = 20.000, k = 1.000` | 0.370275 | 0.000780 | 19.001.000 | 39.000 |
| `n = 40.000, k = 100` | 0.072015 | 0.001637 | 3.990.100 | 79.900 |
| `n = 40.000, k = 1.000` | 0.755933 | 0.001591 | 39.001.000 | 79.000 |
| `n = 80.000, k = 100` | 0.141731 | 0.003187 | 7.990.100 | 159.900 |
| `n = 80.000, k = 1.000` | 1.550841 | 0.003165 | 79.001.000 | 159.000 |

Phiên bản Python và máy đo:
- Phiên bản Python: `Python 3.14.6`
- Máy đo: `Apple M3 Pro`, `macOS 26.7.3`

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n \cdot k)$ | $O(n)$ (không phụ thuộc vào độ lớn của $k$) |
| Bộ nhớ phụ (Big-O) | $O(1)$ | $O(1)$ |
| Kết quả đo | Tăng tuyến tính theo cả `n` và `k`; ở `n = 80.000, k = 1.000` đã mất `1.55s` (với `n = 175.200` sẽ vượt ngưỡng `2s`) | Rất nhanh (~`0.003s` ở `n = 80.000`), hầu như không đổi khi `k` tăng từ `100` lên `1.000` (~490 lần nhanh hơn GP1 ở `n = 80.000, k = 1.000`) |
| Dễ đọc, dễ bảo trì | Rất trực quan (hai vòng lặp lồng nhau) | Ngắn gọn, dễ hiểu với kỹ thuật cửa sổ trượt chuẩn |
| Phù hợp với bối cảnh | Không phù hợp cho dữ liệu 20 năm (`175.200` giờ, `k = 1.000`) | Rất phù hợp: đáp ứng xa dưới 2 giây, không sửa list gốc |

Giải pháp được chọn và lý do:
Chọn **Giải pháp 2 (`busiest_window_v2`)** cho `window_message`. Lý do: từ bảng so sánh, Giải pháp 2 đạt độ phức tạp tối ưu $O(n)$ thời gian và $O(1)$ bộ nhớ phụ, thời gian chạy không bị phình to khi `k = 1.000` (`0.003165s` ở `n = 80.000`), xử lý dữ liệu 20 năm (`175.200` giờ) dễ dàng dưới giới hạn 2 giây, đồng thời mã ngắn gọn và giữ nguyên danh sách đầu vào.

## 6. Chạy tay

Chạy tay trên `[3, 1, 4, 1, 5, 9]` với `k = 3`:

| Khung | Giải pháp 1: tổng, số phép cộng | Giải pháp 2: tổng, số phép cộng |
|---|---|---|
| `0`: `[3, 1, 4]` | `0 + 3 + 1 + 4 = 8`, **3** phép cộng | `0 + 3 + 1 + 4 = 8`, **3** phép cộng |
| `1`: `[1, 4, 1]` | `0 + 1 + 4 + 1 = 6`, **3** phép cộng | `8 - 3 + 1 = 6`, **2** phép cộng/trừ |
| `2`: `[4, 1, 5]` | `0 + 4 + 1 + 5 = 10`, **3** phép cộng | `6 - 1 + 5 = 10`, **2** phép cộng/trừ |
| `3`: `[1, 5, 9]` | `0 + 1 + 5 + 9 = 15`, **3** phép cộng | `10 - 4 + 9 = 15`, **2** phép cộng/trừ |

Tổng số phép tính: Giải pháp 1 thực hiện **12** phép cộng; Giải pháp 2 thực hiện **9** phép cộng/trừ. Cả hai cùng trả về `(3, 15)`.

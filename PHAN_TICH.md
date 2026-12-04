# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n`: `int` (tổng số ô), `k`: `int` (số ô cần chọn) | `int`: số tổ hợp $C(n, k) \ge 1$ | - Bẫy 1 (`k == 0` hoặc `k == n` với `n >= 0`): trả về `1`<br>- Bẫy 2 (`k < 0` hoặc `k > n`): trả về `0`<br>- Bẫy 4 & 5 (`n = 300, k = 150`): trả về số nguyên lớn 89 chữ số chính xác, không `RecursionError` |
| `choose_count_v2(n, k)` | `n`: `int`, `k`: `int` | `int`: cùng giá trị $C(n, k)$ với `choose_count_v1(n, k)` | - Giống hệt `choose_count_v1`: `k == 0` hoặc `k == n` (`n >= 0`) trả `1`; `k < 0` hoặc `k > n` trả `0`; chạy tức thì với `n = 300, k = 150` |
| `prize_message(n, k)` | `n`: `int`, `k`: `int` | `str`: `"Có <count> cách chọn <k> ô trong <n> ô."` | - Bẫy 3 (`n <= 0` hoặc `k <= 0`): `"Dữ liệu trò chơi không hợp lệ."`<br>- Bẫy 2 (`k > n`, với `n > 0, k > 0`): `"Không đủ ô: cần chọn <k> ô nhưng chỉ có <n> ô."`<br>- Bẫy 1 (`n == k > 0`): `"Có 1 cách chọn <k> ô trong <n> ô."`<br>- Bẫy 4 & 5 (`40, 20` và `300, 150`): trả chuỗi chứa đúng số nguyên lớn trong `< 2` giây |

---

## 2. Giải pháp 1 (Đệ quy có ghi nhớ — Memoization / Top-down)

**Ý tưởng:**
Áp dụng công thức truy hồi Pascal: xét ô cuối cùng, số cách chọn $k$ ô trong $n$ ô bằng tổng số cách nếu **chọn ô cuối** ($C(n-1, k-1)$) cộng số cách nếu **bỏ qua ô cuối** ($C(n-1, k)$), kết hợp tính đối xứng $k = \min(k, n - k)$. Để triệt tiêu các nhánh con bị tính lặp lại theo cấp số nhân, ta lưu kết quả từng cặp `(rem_n, rem_k)` vào bộ nhớ đệm (`@lru_cache(maxsize=None)`), giúp mỗi trạng thái chỉ tính đúng một lần.

**Minh họa trên ví dụ ở mục 1 ($n = 5, k = 2$):**
* $C(5, 2) = C(4, 1) + C(4, 2)$
* $C(4, 1) = C(3, 0) + C(3, 1) = 1 + (C(2, 0) + C(2, 1)) = 1 + (1 + (C(1, 0) + C(1, 1))) = 4$
* $C(4, 2) = C(3, 1) + C(3, 2)$ — trong đó $C(3, 1) = 3$ được **lấy trực tiếp từ bộ nhớ đệm**, còn $C(3, 2) = C(2, 1) + C(2, 2) = 2 + 1 = 3 \Rightarrow C(4, 2) = 6$.
* Tổng cộng: $C(5, 2) = 4 + 6 = 10$.

**Mã giả:**
```text
HÀM choose_count_v1(n, k):
    NẾU k < 0 HOẶC k > n THÌ TRẢ VỀ 0
    NẾU k == 0 HOẶC k == n THÌ TRẢ VỀ 1
    k <- min(k, n - k)

    HÀM ĐỆ QUY CÓ NHỚ helper(rem_n, rem_k):
        NẾU rem_k == 0 HOẶC rem_k == rem_n THÌ TRẢ VỀ 1
        TRẢ VỀ helper(rem_n - 1, rem_k - 1) + helper(rem_n - 1, rem_k)

    TRẢ VỀ helper(n, k)
```

## 4. Đo thời gian và số lời gọi

*(Đo trung bình mỗi lần gọi qua 1.000 lần chạy bằng `timeit.timeit`; với GP1 dùng `@lru_cache`, số lời gọi ghi theo dạng `tính mới (misses) / trùng cache (hits)`; GP2 dùng vòng lặp nên số lời gọi đệ quy là `0`, kèm số bước lặp `k`.)*

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| `n = 16, k = 8` | `0.0000559` | `0.00000155` | `80` (`misses=80, hits=49`) | `0` (`8` vòng lặp) |
| `n = 18, k = 9` | `0.0000530` | `0.00000154` | `99` (`misses=99, hits=64`) | `0` (`9` vòng lặp) |
| `n = 20, k = 10` | `0.0000566` | `0.00000174` | `120` (`misses=120, hits=81`) | `0` (`10` vòng lặp) |
| `n = 22, k = 11` | `0.0000678` | `0.00000175` | `143` (`misses=143, hits=100`) | `0` (`11` vòng lặp) |

**Phiên bản Python và máy đo:** Python `3.10.16` (GCC 12.2.0), chạy trên môi trường Linux `x86_64` (gVisor sandbox), đo thời gian bằng mô-đun chuẩn `timeit`.

---

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n \cdot k)$ (tối đa khoảng $k(n - k + 1)$ trạng thái với $k \le n/2$) | $O(k)$ (tối đa $n/2$ bước lặp, mỗi bước nhân và chia nguyên số nguyên lớn) |
| Bộ nhớ phụ, kể cả call stack (Big-O) | $O(n \cdot k)$ cho bảng cache cộng $O(n)$ khung call stack | $O(1)$ (chỉ dùng 1 biến tích lũy `ways`, không tốn call stack) |
| Kết quả đo | Khoảng `53–68 µs` với $n = 16..22$; nhanh hơn đệ quy không cache hàng nghìn lần nhưng chậm hơn GP2 khoảng `35–40` lần | Khoảng `1.5–1.8 µs` với $n = 16..22$; chạy tức thì với `n = 300, k = 150` |
| Dễ đọc, dễ bảo trì | Bám sát công thức tam giác Pascal, trực quan nhưng có thêm tầng hàm lồng và cache | Ngắn gọn, tuyến tính từ đầu đến cuối, ít nhánh rẽ nên dễ đọc và dễ kiểm thử |
| Phù hợp với bối cảnh | Đáp ứng mốc `< 2` giây với `300` chọn `150`, nhưng tốn RAM lưu cache và call stack trên thiết bị Python rút gọn | Rất phù hợp: nhanh nhất, $O(1)$ bộ nhớ phụ, không dùng `math`, không lo `RecursionError` khi mở rộng quy mô |

**Giải pháp được chọn và lý do:** Chọn **Giải pháp 2 (`choose_count_v2`)** cho `prize_message` vì độ phức tạp thời gian nhỏ hơn ($O(k)$ so với $O(n \cdot k)$), tốc độ đo thực tế nhanh hơn khoảng `35–40` lần, bộ nhớ phụ chỉ $O(1)$ (tiết kiệm RAM trên thiết bị chạy bản Python rút gọn), và không phụ thuộc độ sâu call stack nên an toàn khi bản đồ lớn hơn `300` ô.

---

## 6. Chạy tay

*(Trường hợp `5` hộp chọn `2`: `C(5, 2) = 10`.)*

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Bước 1 | Gọi `helper(5, 2)` $\rightarrow$ gọi nhánh trái `helper(4, 1)` và nhánh phải `helper(4, 2)` | Chuẩn hóa `k = min(2, 3) = 2`, khởi tạo `ways = 1` |
| Bước 2 | `helper(4, 1)` $\rightarrow$ `helper(3, 0)` (trả `1`) + `helper(3, 1)` $\rightarrow$ `helper(2, 0)` (trả `1`) + `helper(2, 1)` $\rightarrow$ `helper(1, 0)` + `helper(1, 1)` = `2` $\Rightarrow$ `helper(3, 1) = 3`, `helper(4, 1) = 4` | Vòng lặp `step = 1`: `ways = 1 * (5 - 1 + 1) // 1 = 5` |
| Bước 3 | Quay lên `helper(4, 2)` $\rightarrow$ gọi `helper(3, 1)` (**trùng cache**, lấy ngay `3`) + gọi `helper(3, 2)` | Vòng lặp `step = 2`: `ways = 5 * (5 - 2 + 1) // 2 = 10` |
| Bước 4 | `helper(3, 2)` $\rightarrow$ gọi `helper(2, 1)` (**trùng cache**, lấy ngay `2`) + `helper(2, 2)` (trả `1`) $\Rightarrow$ `helper(3, 2) = 3` | Kết thúc vòng lặp (`step > 2`), trả về `ways = 10` |
| Bước 5 | `helper(4, 2) = 3 + 3 = 6`; tổng tại gốc `helper(5, 2) = 4 + 6 = 10` | — |

**Bài toán con bị tính lặp lại; tổng số lời gọi:** Các bài toán con bị lặp lại trên cây là `(3, 1)` và `(2, 1)` (nếu không có cache, `(2, 1)` sẽ bị khai triển lại thêm lần nữa). Với `choose_count_v1(5, 2)` có `lru_cache`, tổng số lời gọi hàm `helper` là **`11` lời gọi** (`9` lần tính mới `misses` và `2` lần lấy từ cache `hits`); với `choose_count_v2(5, 2)`, số lời gọi đệ quy là **`0`** (chỉ thực hiện `2` bước lặp).
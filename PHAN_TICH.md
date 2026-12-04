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

HÀM choose_count_v2(n, k):
    NẾU k < 0 HOẶC k > n THÌ TRẢ VỀ 0
    NẾU k == 0 HOẶC k == n THÌ TRẢ VỀ 1
    k <- min(k, n - k)
    result <- 1
    LẶP i TỪ 1 ĐẾN k:
        result <- (result * (n - i + 1)) // i
    TRẢ VỀ result
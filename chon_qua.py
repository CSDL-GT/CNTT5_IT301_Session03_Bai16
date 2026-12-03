from functools import lru_cache


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0.

    Ý tưởng: Đệ quy có ghi nhớ (Memoization / Top-down) theo công thức Pascal
    C(n, k) = C(n - 1, k - 1) + C(n - 1, k), kết hợp tính đối xứng k = min(k, n - k).
    Độ phức tạp: Thời gian O(n * k), bộ nhớ phụ O(n * k).
    """
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1

    k = min(k, n - k)

    @lru_cache(maxsize=None)
    def _count_memo(rem_n, rem_k):
        if rem_k == 0 or rem_k == rem_n:
            return 1
        return _count_memo(rem_n - 1, rem_k - 1) + _count_memo(rem_n - 1, rem_k)

    return _count_memo(n, k)


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai.

    Ý tưởng: Vòng lặp nhân dồn số nguyên (Bottom-up Iteration) theo công thức
    C(n, k) = prod_{i=1..k} (n - i + 1) // i với k = min(k, n - k), không dùng số thực.
    Độ phức tạp: Thời gian O(k) <= O(n/2), bộ nhớ phụ O(1).
    """
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1

    k = min(k, n - k)
    ways = 1
    for step in range(1, k + 1):
        ways = ways * (n - step + 1) // step
    return ways


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn (choose_count_v2).

    Ý tưởng: Kiểm tra lần lượt bẫy dữ liệu không hợp lệ (n <= 0 hoặc k <= 0),
    bẫy thiếu ô (k > n), sau đó gọi choose_count_v2(n, k) để định dạng thông báo.
    Độ phức tạp: Thời gian O(min(k, n - k)), bộ nhớ phụ O(1) cho mỗi lần tính mới.
    """
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    total_ways = choose_count_v2(n, k)
    return f"Có {total_ways} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
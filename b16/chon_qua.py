"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn".

choose_count_v1: đệ quy theo quy tắc Pascal, O(2^n) thời gian, O(n) call stack.
choose_count_v2: công thức nhân-chia nguyên từng bước, O(min(k, n-k)) thời gian,
O(1) bộ nhớ phụ.
"""

from functools import lru_cache


def choose_count_v1(n, k):
    """Đếm bằng đệ quy Pascal; thời gian O(2^n), call stack O(n)."""
    # Ngoài miền hợp lệ không có cách chọn.
    if k < 0 or k > n:
        return 0

    # Trường hợp cơ sở: chọn 0 ô hoặc chọn tất cả n ô đều chỉ có 1 cách.
    if k == 0 or k == n:
        return 1

    # Phần ghép: chọn ô cuối hoặc không chọn ô cuối.
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


def choose_count_v2(n, k):
    """Đếm bằng công thức nhân-chia nguyên; O(min(k, n-k)) thời gian, O(1) bộ nhớ."""
    # Ngoài miền hợp lệ không có cách chọn.
    if k < 0 or k > n:
        return 0

    # Chọn k ô tương đương bỏ n-k ô; dùng số bước ít hơn.
    k = min(k, n - k)

    # Trường hợp cơ sở sau khi rút gọn.
    if k == 0:
        return 1

    # Tính C(n,k) tuần tự; phép chia ở mỗi bước luôn chia hết,
    # nên kết quả luôn là số nguyên chính xác, không qua số thực.
    result = 1
    for i in range(1, k + 1):
        result = result * (n - k + i) // i
    return result


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Tạo thông báo; dùng choose_count_v2 để xử lý nhanh cả bản đồ lớn."""
    # Dữ liệu trò chơi phải có n và k dương.
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."

    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."

    count = choose_count_v2(n, k)
    return f"Có {count} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))

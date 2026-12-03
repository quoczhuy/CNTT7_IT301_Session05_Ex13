"""Tìm khung giờ cao điểm của một quận cho đội tài xế GrabBike."""


def busiest_window_v1(trips, k):
    """
    Ý tưởng: Giải pháp vét cạn — với mỗi vị trí bắt đầu start từ 0 đến n - k,
    cộng lại toàn bộ k phần tử liên tiếp để tìm khung có tổng lớn nhất.
    Dùng dấu '>' nghiêm ngặt để giữ khung sớm nhất khi bằng nhau; không sửa trips.
    Độ phức tạp thời gian: O(n * k); bộ nhớ phụ: O(1).
    """
    total_hours = len(trips)
    if k <= 0 or k > total_hours:
        return None

    best_start = 0
    best_sum = -1
    for start in range(total_hours - k + 1):
        window_sum = 0
        for offset in range(k):
            window_sum += trips[start + offset]
        if start == 0 or window_sum > best_sum:
            best_sum = window_sum
            best_start = start
    return best_start, best_sum


def busiest_window_v2(trips, k):
    """
    Ý tưởng: Cửa sổ trượt (Sliding Window) — tính tổng k giờ đầu tiên một lần,
    sau đó ở mỗi bước trượt sang phải 1 giờ chỉ trừ phần tử rời khung và cộng phần tử mới vào,
    không dùng sum() trên lát cắt và không sửa trips.
    Độ phức tạp thời gian: O(n); bộ nhớ phụ: O(1).
    """
    total_hours = len(trips)
    if k <= 0 or k > total_hours:
        return None

    window_sum = 0
    for index in range(k):
        window_sum += trips[index]

    best_start = 0
    best_sum = window_sum

    for start in range(1, total_hours - k + 1):
        window_sum = window_sum - trips[start - 1] + trips[start + k - 1]
        if window_sum > best_sum:
            best_sum = window_sum
            best_start = start

    return best_start, best_sum


def window_message(trips, k):
    """
    Ý tưởng: Dùng busiest_window_v2 (O(n)) để trả về thông báo khung giờ cao điểm
    hoặc thông báo lỗi khi k <= 0 / chưa đủ dữ liệu.
    Độ phức tạp thời gian: O(n); bộ nhớ phụ: O(1).
    """
    if k <= 0:
        return "Độ dài khung giờ phải lớn hơn 0."

    result = busiest_window_v2(trips, k)
    if result is None:
        return f"Chưa đủ dữ liệu: cần ít nhất {k} giờ."

    start, total = result
    return f"Cao điểm {k} giờ: từ giờ thứ {start} đến giờ thứ {start + k - 1}, {total} chuyến."


if __name__ == "__main__":
    day = [12, 8, 5, 4, 6, 20, 45, 60, 38, 25, 30, 41, 50, 33, 28, 31, 47, 66, 58, 40, 27, 22, 18, 15]
    print(window_message(day, 3))
    print(window_message(day, 1))
    print(window_message([5, 9, 9, 5], 2))
    print(window_message(day[:2], 3))
    print(window_message(day, 0))
    year = [(h * 37) % 101 for h in range(24 * 365 * 20)]
    print(window_message(year, 1000))

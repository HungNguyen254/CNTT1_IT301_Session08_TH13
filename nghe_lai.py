"""Nghe lại bài cách đây k lượt: nhật ký nghe là danh sách liên kết đơn, chỉ có node đầu (bài nghe sớm nhất)."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def build_log(values):
    """Có sẵn: tạo nhật ký nghe từ một list chuỗi, trả về node đầu (None nếu list rỗng)."""
    head = None
    for value in reversed(values):
        head = Node(value, head)
    return head


def kth_from_end_v1(head, k):
    """Giải pháp 1: đếm tổng số node n ở lượt duyệt thứ nhất, rồi đi n - k bước từ head ở lượt duyệt thứ hai."""
    if k <= 0:
        return None
    total = 0
    current = head
    while current is not None:
        total += 1
        current = current.next
    if k > total:
        return None
    current = head
    for step in range(total - k):
        current = current.next
    return current.value


def kth_from_end_v2(head, k):
    """Giải pháp 2: hai con trỏ, fast đi trước k bước rồi cả hai cùng đi tới khi fast ở node cuối; chỉ duyệt một lượt."""
    if k <= 0:
        return None
    slow = head
    fast = head
    for step in range(k):
        if fast is None:
            return None
        fast = fast.next
    if fast is None:
        return head.value
    while fast is not None:
        fast = fast.next
        slow = slow.next
    return slow.value


def replay_message(head, k):
    """Trả về thông báo cho nút "Nghe lại", dùng giải pháp 2 (hai con trỏ) đã chọn ở phần phân tích."""
    if head is None:
        return "Nhật ký nghe đang trống."
    if k <= 0:
        return "Số lượt phải từ 1 trở lên."
    song = kth_from_end_v2(head, k)
    if song is None:
        return f"Không có bài cách đây {k} lượt nghe."
    return f"Bài cách đây {k} lượt nghe: {song}"


if __name__ == "__main__":
    log = build_log([
        "ZM001 - Bình minh trên phố",
        "ZM002 - Mưa đêm",
        "ZM003 - Đường về nhà",
        "ZM002 - Mưa đêm",
        "ZM004 - Phố cũ",
    ])
    for k in [1, 2, 5, 6, 0]:
        print(replay_message(log, k))
    print(replay_message(None, 1))
    print("Giải pháp 1:", kth_from_end_v1(log, 3), "| Giải pháp 2:", kth_from_end_v2(log, 3))

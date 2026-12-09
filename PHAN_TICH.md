# Phân tích và thiết kế: nút "Nghe lại bài cách đây k lượt"

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_from_end_v1(head, k)` | `head`: node đầu của danh sách liên kết đơn (hoặc `None`); `k`: số nguyên | Chuỗi `value` của node thứ `k` tính từ cuối | Bẫy 1 (`k` > số node): `None`. Bẫy 2 (`k` <= 0): `None`. Bẫy 3 (`head` là `None`): `None`. Bẫy 4: nhật ký giữ nguyên. Bẫy 5 (`k` = độ dài): value của node đầu |
| `kth_from_end_v2(head, k)` | như trên | như trên | như trên |
| `replay_message(head, k)` | như trên | `"Bài cách đây {k} lượt nghe: {value}"` | Bẫy 1: `"Không có bài cách đây {k} lượt nghe."` Bẫy 2: `"Số lượt phải từ 1 trở lên."` Bẫy 3 (`head` là `None`, mọi `k`): `"Nhật ký nghe đang trống."` |

## 2. Giải pháp 1

Ý tưởng: Đi qua nhật ký **một lượt đầu** để đếm tổng số node `n`. Sau đó đi qua **lượt thứ hai** đúng `n - k` bước từ `head` tới node cần lấy. Nếu `k` không hợp lệ (`k` <= 0 hoặc `k` > `n`) trả về `None`.

Hình minh họa (nhật ký 5 node, k = 2):

```plaintext
Lượt 1 — đếm:    [ZM001] -> [ZM002] -> [ZM003] -> [ZM002] -> [ZM004] -> None     => n = 5
Lượt 2 — đi n-k = 3 bước:
                 [ZM001] -> [ZM002] -> [ZM003]   (dừng ở đây, trả về "ZM003 - Đường về nhà")
                              1 bước    2 bước    3 bước
```

Mã giả:

```plaintext
kth_from_end_v1(head, k):
    nếu k <= 0: trả về None
    n = 0; current = head
    trong khi current khác None:      # lượt 1: đếm số node
        n = n + 1; current = current.next
    nếu k > n: trả về None
    current = head
    lặp (n - k) lần:                  # lượt 2: đi tới node cần lấy
        current = current.next
    trả về current.value
```

## 3. Giải pháp 2

Ý tưởng: Dùng **hai con trỏ** `fast` và `slow` cùng xuất phát từ `head`. Trước hết cho `fast` đi trước đúng `k` bước; nếu giữa đường `fast` chạm `None` nghĩa là `k` lớn hơn số node → trả về `None`. Sau đó cho cả hai con trỏ đi cùng nhau tới khi `fast` ở node cuối (`fast.next` là `None`); lúc đó `slow` đang đứng ở node thứ `k` tính từ cuối.

Hình minh họa (nhật ký 5 node, k = 2):

```plaintext
Khởi tạo, fast đi trước k = 2 bước:
  slow: [ZM001]                    fast: [ZM003]
Cả hai cùng đi tới khi fast ở node cuối:
  slow:                      [ZM003]   fast:                      [ZM004] -> None
  (fast.next là None, dừng) => trả về "ZM003 - Đường về nhà"
```

Mã giả:

```plaintext
kth_from_end_v2(head, k):
    nếu k <= 0: trả về None
    fast = head; slow = head
    lặp k lần:                        # fast đi trước k bước
        nếu fast là None: trả về None
        fast = fast.next
    nếu fast là None: trả về head.value   # k bằng đúng số node, node cần lấy là node đầu
    trong khi fast.next khác None:    # hai con trỏ cùng đi
        fast = fast.next; slow = slow.next
    trả về slow.value
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n) | O(n) |
| Bộ nhớ dùng thêm (Big-O) | O(1) | O(1) |
| Số lượt duyệt qua nhật ký | 2 lượt (lượt 1 toàn bộ, lượt 2 n - k bước) | 1 lượt liên tục (fast đi n bước, slow đi n - k bước, không quay lại đầu) |
| Dễ đọc, dễ bảo trì | Rất dễ đọc, đúng trực giác "đếm rồi lấy"; dễ kiểm tra bẫy `k` > `n` | Hơi khó hình dùng hơn với người mới (cần nhớ hai con trỏ và trường hợp `fast` rơi ra ngoài), nhưng vẫn gọn |
| Phù hợp với bối cảnh | Tốt khi muốn code đơn giản, ít rủi ro sai đơn vị | Tốt hơn khi nhật ký dài vì chỉ duyệt một lượt, không phải đi lại từ đầu |

Giải pháp được chọn cho `replay_message` và lý do: **chọn Giải pháp 2 (hai con trỏ)**. Theo bảng so sánh, hai giải pháp cùng O(n) thời gian và O(1) bộ nhớ, nhưng Giải pháp 2 chỉ duyệt qua nhật ký **một lượt** — với nhật ký của một phiên nghe dài (hàng nghìn lượt), không phải quay lại đầu để duyệt lần thứ hai nên nhanh hơn trên thực tế; đồng thời không cần biết trước độ dài, đúng với dữ liệu máy chủ chỉ gửi `head`.

## 5. Chạy tay

Nhật ký mẫu (5 node): `ZM001 -> ZM002 -> ZM003 -> ZM002 -> ZM004 -> None`

### Giải pháp 1, k = 2

| Bước | Giá trị các biến |
|---|---|
| Kiểm tra k | k = 2 > 0, hợp lệ |
| Lượt 1: current = ZM001, n = 0 | n = 0 |
| current = ZM002 | n = 1 |
| current = ZM003 | n = 2 |
| current = ZM002 | n = 3 |
| current = ZM004 | n = 4 |
| current = None (hết) | n = 5 |
| Kiểm tra k = 2 <= n = 5 | hợp lệ |
| Lượt 2: current = ZM001 | đi (n - k) = 3 bước |
| bước 1 | current = ZM002 |
| bước 2 | current = ZM003 |
| bước 3 | current = ZM002 |
| Kết quả | trả về `"ZM002 - Mưa đêm"` |

### Giải pháp 1, k = 6

| Bước | Giá trị các biến |
|---|---|
| Kiểm tra k | k = 6 > 0, hợp lệ |
| Lượt 1: đếm như trên | n = 5 |
| Kiểm tra k = 6 > n = 5 | trả về `None` |

### Giải pháp 2, k = 2

| Bước | Giá trị các biến |
|---|---|
| Kiểm tra k | k = 2 > 0, hợp lệ |
| fast = slow = ZM001 | |
| fast đi trước 2 bước | fast = ZM003, slow = ZM001 |
| Vòng lặp, fast.next = ZM002 ≠ None | fast = ZM004, slow = ZM002 |
| Vòng lặp, fast.next = None | dừng |
| Kết quả | trả về `slow.value` = `"ZM002 - Mưa đêm"` |

### Giải pháp 2, k = 6

| Bước | Giá trị các biến |
|---|---|
| Kiểm tra k | k = 6 > 0, hợp lệ |
| fast = slow = ZM001 | |
| Bước 1 của fast | fast = ZM002 |
| Bước 2 | fast = ZM003 |
| Bước 3 | fast = ZM004 |
| Bước 4 | fast = None |
| fast là None trước khi đi đủ 6 bước | trả về `None` |

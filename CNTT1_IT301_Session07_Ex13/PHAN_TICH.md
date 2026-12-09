# Phân tích và thiết kế: nút "Nghe lại bài cách đây k lượt"

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_from_end_v1(head, k)` | `head`: `Node` hoặc `None`, `k`: `int` | Chuỗi `value` (`str`) của node thứ `k` tính từ cuối | `None` (khi `head is None`, `k <= 0`, hoặc `k >` tổng số node) |
| `kth_from_end_v2(head, k)` | `head`: `Node` hoặc `None`, `k`: `int` | Chuỗi `value` (`str`) của node thứ `k` tính từ cuối | `None` (khi `head is None`, `k <= 0`, hoặc `k >` tổng số node) |
| `replay_message(head, k)` | `head`: `Node` hoặc `None`, `k`: `int` | `"Bài cách đây {k} lượt nghe: {value}"` (`str`) | - Nhật ký trống (`head is None`): `"Nhật ký nghe đang trống."`<br>- `k <= 0`: `"Số lượt phải từ 1 trở lên."`<br>- `k >` tổng số bài: `"Không có bài cách đây {k} lượt nghe."` |

## 2. Giải pháp 1

Đếm tổng số node (`count`) trong danh sách ở lượt duyệt thứ nhất, quy đổi vị trí thứ `k` tính từ cuối sang vị trí tính từ đầu theo công thức `position = count - k + 1`, sau đó duyệt từ `head` ở lượt thứ hai đến đúng thứ tự `position` để lấy giá trị.

Hình minh họa:

```text
Ví dụ danh sách 5 bài (count = 5), cần tìm k = 2 từ cuối:
Vị trí từ đầu:   1        2        3        4        5
               [ZM001]->[ZM002]->[ZM003]->[ZM002]->[ZM004]->None
                                           ^
Công thức: position = 5 - 2 + 1 = 4 -------| (Duyệt lượt 2 dừng ở num = 4)

Mã giả:
HÀM kth_from_end_v1(head, k):
    tmp <- head
    count <- 0
    TRONG KHI tmp != None:
        count <- count + 1
        tmp <- tmp.next

    position <- count - k + 1
    NẾU position <= 0 HOẶC k <= 0 HOẶC head == None:
        TRẢ VỀ None

    num <- 0
    tmp <- head
    TRONG KHI tmp != None:
        num <- num + 1
        NẾU num == position:
            TRẢ VỀ tmp.value
        tmp <- tmp.next
## 3. Giải pháp 2

Ý tưởng:
Sử dụng hai con trỏ (tmp đi trước, data đi sau). Cho tmp chạy trước k bước để tạo khoảng cách cố định bằng k giữa hai con trỏ; sau đó cho cả hai cùng tiến từng bước cho đến khi tmp chạm None, lúc này data dừng lại ở đúng node thứ k tính từ cuối chỉ trong 1 lượt duyệt.
Hình minh họa:
Ví dụ danh sách 5 bài, k = 2:

Bước 1: Cho tmp đi trước k = 2 bước từ head
[ZM001] -> [ZM002] -> [ZM003] -> [ZM002] -> [ZM004] -> None
  ^                     ^
 data                  tmp   (khoảng cách = 2 bước)

Bước 2: Cả hai cùng tiến từng bước tới khi tmp == None
[ZM001] -> [ZM002] -> [ZM003] -> [ZM002] -> [ZM004] -> None
                                   ^                     ^
                                  data                  tmp (dừng, trả về data.value)
Mã giả:
HÀM kth_from_end_v2(head, k):
    tmp <- head
    NẾU tmp == None HOẶC k <= 0:
        TRẢ VỀ None

    LẶP i TỪ 0 ĐẾN k - 1:
        NẾU tmp == None:
            TRẢ VỀ None
        tmp <- tmp.next

    data <- head
    TRONG KHI tmp != None:
        tmp <- tmp.next
        data <- data.next

    TRẢ VỀ data.value
## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | $O(n)$| $O(n)$|
| Bộ nhớ dùng thêm (Big-O) | $O(1)$| $O(1)$|
| Số lượt duyệt qua nhật ký | 2 lượt (1 lượt đếm độ dài + 1 lượt tìm node)| 1 lượt duy nhất|
| Dễ đọc, dễ bảo trì | Rất trực quan, dễ hình dung qua chỉ số thứ tự| Ngắn gọn nhưng cần hiểu rõ khoảng cách hai con trỏ|
| Phù hợp với bối cảnh | Phù hợp nhật ký ngắn hoặc cần biết trước tổng số lượt nghe| Tối ưu cho nhật ký dài hoặc luồng dữ liệu chỉ duyệt 1 lần|

Giải pháp được chọn cho `replay_message` và lý do:
Trong code hiện tại, hàm replay_message đang gọi kth_from_end_v1 vì logic tính vị trí count - k + 1 tường minh, dễ kiểm tra và độ phức tạp $O(n)$ hoàn toàn đáp ứng tốt tốc độ phản hồi tức thì cho danh sách lịch sử nghe nhạc.
## 5. Chạy tay

### Giải pháp 1, k = 2

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo| tmp = ZM001, count = 0|
| Vòng lặp 1 (đếm độ dài)| Duyệt qua ZM001 $\rightarrow$ ZM004 $\rightarrow$ None; kết thúc với count = 5, tmp = None|
| Tính vị trí & kiểm tra bẫy| position = 5 - 2 + 1 = 4; điều kiện position <= 0 or k <= 0 or head is None là False|
| Khởi tạo vòng lặp 2| num = 0, tmp = ZM001|
| Lần lặp 1| num = 1 (!= 4), tmp sang ZM002|
| Lần lặp 2| num = 2 (!= 4), tmp sang ZM003|
| Lần lặp 3| num = 3 (!= 4), tmp sang ZM002 (vị trí thứ 4)|
| Lần lặp 4| num = 4 (== position) $\rightarrow$ Trả về "ZM002 - Mưa đêm"|

### Giải pháp 1, k = 6
| Bước | Giá trị các biến |
|---|---|
| Khởi tạo| tmp = ZM001, count = 0|
| Vòng lặp 1 (đếm độ dài)| Duyệt hết 5 node; kết thúc với count = 5, tmp = None|
| Tính vị trí & kiểm tra bẫy| position = 5 - 6 + 1 = 0|
| Kiểm tra điều kiện dừng| position <= 0 là True $\rightarrow$ Trả về None ngay lập tức (không chạy vòng lặp 2)|

### Giải pháp 2, k = 2
| Bước | Giá trị các biến |
|---|---|
| Khởi tạo & kiểm tra đầu vào| tmp = ZM001, k = 2; tmp is None or k <= 0 là False|
| Vòng for (i = 0)| tmp không None, tiến sang ZM002|
|Vòng for (i = 1)| tmp không None, tiến sang ZM003 (kết thúc vòng for)|
| Khởi tạo data| data = ZM001, tmp = ZM003|
| Vòng while (node 1)| tmp sang ZM002 (node 4), data sang ZM002 (node 2)|
| Vòng while (node 2)| tmp sang ZM004 (node 5), data sang ZM003 (node 3)|
| Vòng while (node 3)| tmp sang None, data sang ZM002 (node 4)|
| Kết thúc| tmp is None nên dừng vòng lặp $\rightarrow$ Trả về data.value là "ZM002 - Mưa đêm"|

### Giải pháp 2, k = 6

| Bước | Giá trị các biến |
|---|---|
| Khởi tạo & kiểm tra đầu vào| tmp = ZM001, k = 6; tmp is None or k <= 0 là False|
| Vòng for (i = 0 $\rightarrow$ 4)| tmp lần lượt đi qua ZM002, ZM003, ZM002, ZM004 và chạm None ở cuối lượt i = 4|
|Vòng for (i = 5)|Kiểm tra if tmp is None: thấy True $\rightarrow$ Trả về None ngay trong vòng for|

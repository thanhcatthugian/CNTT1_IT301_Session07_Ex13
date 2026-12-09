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
    """Giải pháp thứ nhất của bạn. Trả về value của node thứ k tính từ cuối, hoặc None (xem đề, mục 2.1)."""
    tmp = head
    count = 0
    while tmp is not None:
        count+=1
        tmp = tmp.next
    position = count-k+1
    if position<=0 or k<= 0 or head is None:
        return None
    num = 0
    tmp = head
    while tmp is not None:
        num+=1
        if num == position:
            return tmp.value
        tmp = tmp.next
    

def kth_from_end_v2(head, k):
    """Giải pháp thứ hai của bạn, khác cách làm với giải pháp thứ nhất. Trả về như mục 2.1."""
    tmp = head 
    if tmp is None or k<=0:
        return None
    for i in range(k):
        if tmp is None:
            return None
        tmp = tmp.next
    data = head
    while tmp is not None:
        tmp = tmp.next
        data = data.next
    return data.value


def replay_message(head, k):
    """Trả về thông báo cho nút "Nghe lại" (xem đề, mục 2.2)."""
    if head is None:
        return "Nhật ký nghe đang trống."
    if k<=0:
        return "Số lượt phải từ 1 trở lên."
    data = kth_from_end_v1(head,k)
    if data is None:
        return (f"Không có bài cách đây {k} lượt nghe.")
    return(f"Bài cách đây {k} lượt nghe: {data}")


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

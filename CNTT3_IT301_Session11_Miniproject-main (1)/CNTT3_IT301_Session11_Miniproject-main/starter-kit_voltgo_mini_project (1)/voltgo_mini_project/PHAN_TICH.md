# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Vũ Anh Đức(B25DTCN078)
- **Lớp:** IT301A-KS25
- **Link repository:** (điền link GitHub của bạn)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** (điền, ví dụ: Intel Core i5-xxxx, Windows 11, Python 3.12)

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng                                | Cấu trúc đã chọn                                                                                      | Thao tác chính và Big-O              | Lý do chọn                                                                                                                                      | Phương án đã loại và vì sao                                                                                                                                                                 |
| ---------------------------------------- | ----------------------------------------------------------------------------------------------------- | ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Hàng xe chờ (FR-01, FR-05)               | Hai `LinkedQueue`: một hàng ưu tiên (pin < 20%), một hàng thường                                      | `enqueue` O(1), `dequeue` O(1)       | Xe đến trước được gọi trước, nên cần "vào cuối, ra đầu". Có con trỏ `tail` nên thêm cuối không phải duyệt.                                      | `list` với `pop(0)`: mỗi lần lấy đầu phải dịch cả list, O(n). Một hàng duy nhất sắp theo pin: chèn đúng chỗ mất O(n), và xe pin yếu luôn chen lên trước.                                    |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` + biến đếm `_lien_tiep`                                                             | `goi_xe` O(1)                        | Chỉ cần xem hàng nào rỗng và đã gọi mấy xe ưu tiên liên tiếp, không phải duyệt gì.                                                              | Ưu tiên tuyệt đối (luôn gọi hàng ưu tiên trước): xe thường bị bỏ quên mãi, đúng lỗi mà trạm đang gặp. Gộp một hàng rồi chèn theo "trọng số": chèn O(n), khó làm đúng quy tắc 3 xe rồi 1 xe. |
| Xe rời hàng chờ (FR-07)                  | `LinkedQueue.roi_hang`: duyệt từ `head` tìm node đầu tiên có biển số, rồi nối node trước với node sau | O(n)                                 | Hàng chờ không sắp theo biển số, nên chỉ còn cách tìm lần lượt. Phải cập nhật đúng `head`, `tail`, `_size` khi bỏ node ở đầu, giữa, cuối.       | `dict`/`set` để tra cứu nhanh: đề cấm (C-03). Danh sách liên kết đôi: vẫn phải tìm biển số O(n), lại tốn thêm con trỏ `prev`.                                                               |
| Lịch sạc có Hoàn tác, Làm lại (FR-03)    | `list` `ds_lich` + hai `LinkedStack` (`_lich_su`, `_lam_lai`)                                         | `push`, `pop` O(1); `huy_lich` O(n)  | Thao tác gần nhất phải được hoàn tác trước (vào sau, ra trước), đúng kiểu ngăn xếp. Mỗi thao tác chỉ ghi gọn, ví dụ `("huy", bien_so, vi_tri)`. | Lưu bản sao cả danh sách sau mỗi thao tác: tốn O(n) bộ nhớ cho mỗi thao tác. Dùng hàng đợi: lấy ra theo thứ tự cũ nhất trước, hoàn tác sai thứ tự.                                          |
| Danh sách 5 xe vừa gọi (FR-06)           | `collections.deque(maxlen=5)`                                                                         | `append` O(1), tự bỏ phần tử cũ nhất | Chỉ cần giữ 5 xe mới nhất, `maxlen` tự làm việc này nên không cần code thêm.                                                                    | `list` rồi cắt `[-5:]` hoặc `pop(0)`: phải tự xử lý. `LinkedQueue`: phải tự đếm và bỏ xe cũ.                                                                                                |
| Tính tiền theo bậc (FR-08)               | Đệ quy trên list `bang_gia` (lấy bậc đầu, phần còn lại gọi tiếp với `bang_gia[1:]`)                   | O(k) lần gọi, k là số bậc            | Mỗi lần xử lý một bậc rồi giao phần còn lại cho chính hàm, đúng với mọi bảng giá. Đề yêu cầu đệ quy.                                            | Vòng lặp: đề cấm. Viết cứng `if/elif` cho 3 bậc: sai khi đổi bảng giá.                                                                                                                      |

## 2. Độ phức tạp các phương thức

| Phương thức                     | Big-O (xấu nhất) | Lý do (một câu)                                                                                 |
| ------------------------------- | ---------------- | ----------------------------------------------------------------------------------------------- |
| LinkedQueue.enqueue             | O(1)             | Có `tail` nên nối node mới vào cuối, không duyệt.                                               |
| LinkedQueue.dequeue             | O(1)             | Chỉ bỏ node ở `head` và dời `head` sang node kế.                                                |
| LinkedQueue.roi_hang            | O(n)             | Phải duyệt từ `head` tìm node đầu tiên có giá trị cần bỏ.                                       |
| LichSac.huy_lich                | O(n)             | Tìm biển số trong `ds_lich` và xoá làm các phần tử sau phải dịch lên.                           |
| LichSac.hoan_tac (thao tác huỷ) | O(n)             | `pop` O(1), nhưng chèn lại biển số vào đúng `vi_tri` trong `ds_lich` phải dịch các phần tử sau. |
| TramSac.xe_den                  | O(n)             | Kiểm tra trùng phải duyệt cả hai hàng, còn `enqueue` chỉ O(1).                                  |
| TramSac.goi_xe                  | O(1)             | Chỉ kiểm tra rỗng, `dequeue` và `append` vào `deque`, không duyệt gì.                           |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
(Chạy python main.py, chọn 10, dán bảng in ra vào đây)
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | ... | ... | ...
40000 | ... | ... | ...
80000 | ... | ... | ...
```



- Với mỗi cột, lấy dòng 40000 chia dòng 20000, rồi dòng 80000 chia dòng 40000. Ghi ra "tăng khoảng mấy lần".
- Lý thuyết: `list.pop(0)` mỗi lần phải dịch cả list nên tổng là O(n²), n gấp đôi thì thời gian tăng khoảng 4 lần. `LinkedQueue.dequeue` và `deque.popleft` mỗi lần O(1) nên tổng là O(n), n gấp đôi thì tăng khoảng 2 lần.
- Nếu số đo của bạn lệch lý thuyết (ví dụ list tăng chưa tới 4 lần), hãy nói thẳng và đoán lý do (n còn nhỏ, máy đang chạy việc khác).

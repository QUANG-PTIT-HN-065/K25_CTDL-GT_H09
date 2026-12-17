# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 09
- **Họ tên:Trần Minh Quang**
- **Lớp:CNTT1**
- **Link repository:[github.com/QUANG-PTIT-HN-065/K25_CTDL-GT_H09](https://github.com/QUANG-PTIT-HN-065/K25_CTDL-GT_H09)**
- **Công cụ AI đã dùng GeminiĐúng:**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Khách tiêm rời hàng chờ

> Chấm trực tiếp trên file vaxpoint/hang_doi.py (phương thức roi_hang).

- [X] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file vaxpoint/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
>> python -m pytest -q test_roi_hang.py
..                                                                                                                                               [100%]
================================================================== warnings summary ===================================================================
..\..\..\..\AppData\Local\Programs\Python\Python314\Lib\site-packages\langsmith\_internal\_beta_decorator.py:70: 13 warnings
  C:\Users\doanv\AppData\Local\Programs\Python\Python314\Lib\site-packages\langsmith\_internal\_beta_decorator.py:70: DeprecationWarning: 'asyncio.iscoroutinefunction' is deprecated and slated for removal in Python 3.16; use inspect.iscoroutinefunction() instead
    if asyncio.iscoroutinefunction(func):

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2 passed, 13 warnings in 0.05s
```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("VX-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có VX-111, khách tiêm đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng VX-111, VX-222, VX-333; khách tiêm cuối rời hàng, sau đó thêm VX-444
   roi_hang trả True; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm VX-444: to_list() = ['VX-111', 'VX-222', 'VX-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng VX-111, VX-222; gọi roi_hang("VX-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['VX-111', 'VX-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp                                                          | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
| ---------------------------------------------------------------------- | --------------------------- | ------------------ |
| TH1. Hàng rỗng                                                       | Đúng                      |                    |
| TH2. Hàng chỉ có 1 khách tiêm, khách tiêm đó rời hàng       | Đúng                      |                    |
| TH3. Khách tiêm cuối rời hàng, sau đó thêm 1 khách tiêm mới | Đúng                      |                    |
| TH4. Mã tiêm chủng không có trong hàng                           | Đúng                      |                    |

### b) Độ phức tạp của roi_hang

| Bước                                                              | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                                                                                                  |
| ------------------------------------------------------------------- | ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Tìm node có giá trị value                                       | **$O(n)$**           | Trong trường hợp xấu nhất (node nằm ở cuối hoặc không tồn tại), phải duyệt tuần tự qua toàn bộ **$n$** node từ `head` đến hết hàng |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                         | Chỉ cần cập nhật một số lượng cố định các con trỏ (`prev.next`, và `head`/`tail` nếu cần) mà không cần lặp.                               |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?


Không giảm, độ phức tạp tổng thể vẫn là **$O(n)$**. Dù danh sách liên kết đôi giúp gỡ một node trong **$O(1)$** mà không cần biến `prev` khi đã giữ tham chiếu tới node đó, hàm `roi_hang(value)` vẫn phải duyệt tuần tự tối đa **$n$** node để tìm mã tiêm chủng tương ứng.

```

```

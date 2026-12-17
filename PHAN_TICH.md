# PHÂN TÍCH – Bài gom chuyến theo quận (Xanh SM)

## 1. Truy vết mã cũ trên bảy chuyến

Khởi tạo:

```python
groups = dict.fromkeys(
    ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"], []
)
```

Cả ba khóa đều trỏ tới **cùng một đối tượng list**. Gọi list chung đó là `L`.

| Sau chuyến | Thao tác của mã cũ | `groups` sau chuyến |
|---|---|---|
| CX101 – Ba Đình | `L.append("CX101")` | Ba Đình: `[CX101]`; Cầu Giấy: `[CX101]`; Hai Bà Trưng: `[CX101]` |
| CX102 – Cầu Giấy | `L.append("CX102")` | Cả ba: `[CX101, CX102]` |
| CX103 – Ba Đình | `L.append("CX103")` | Cả ba: `[CX101, CX102, CX103]` |
| CX104 – Long Biên | Gán `"Khác" = [CX104]` | Ba quận theo dõi cùng `[CX101, CX102, CX103]`; Khác: `[CX104]` |
| CX105 – Cầu Giấy | `L.append("CX105")` | Ba quận cùng `[CX101, CX102, CX103, CX105]`; Khác: `[CX104]` |
| CX106 – Ba Đình | `L.append("CX106")` | Ba quận cùng `[CX101, CX102, CX103, CX105, CX106]`; Khác: `[CX104]` |
| CX107 – Gia Lâm | Gán lại `"Khác" = [CX107]` | Ba quận giữ list chung; Khác: `[CX107]` |

Có **một đối tượng list khác nhau** được các quận theo dõi tham chiếu. Có thể kiểm chứng:

```python
print(id(groups["Ba Đình"]))
print(id(groups["Cầu Giấy"]))
print(id(groups["Hai Bà Trưng"]))
```

Ba giá trị `id` giống nhau. Nguyên nhân: `dict.fromkeys(keys, value)` dùng chính một đối tượng `value` cho mọi khóa, không tạo bản sao list cho từng khóa.

## 2. Khởi tạo list riêng cho từng quận

Dùng dictionary comprehension:

```python
groups = {district: [] for district in districts}
```

Biểu thức `[]` được tạo mới ở mỗi lượt lặp, do đó mỗi quận có list độc lập. Cũng có thể dùng vòng lặp:

```python
groups = {}
for district in districts:
    groups[district] = []
```

## 3. Vì sao khóa "Khác" chỉ còn chuyến cuối?

Dòng gây lỗi:

```python
groups["Khác"] = [code]
```

Mỗi chuyến ngoài danh sách lại gán một list mới vào cùng khóa `"Khác"`, ghi đè list trước đó. Vì vậy chỉ còn `CX107`.

Sửa bằng `setdefault`:

```python
groups.setdefault("Khác", []).append(code)
```

Hoặc kiểm tra khóa:

```python
if "Khác" not in groups:
    groups["Khác"] = []
groups["Khác"].append(code)
```

Cả hai cách đều có độ phức tạp **O(1) trung bình cho mỗi chuyến** với thao tác từ điển. `setdefault` ngắn gọn hơn. Trong trường hợp xấu của hash collision, thao tác từ điển có thể chậm hơn O(1).

## 4. Sửa hàm busiest

Mã cũ:

```python
return max(groups, key=len)
```

`max` duyệt các **khóa** của dict. `key=len` lấy độ dài chuỗi tên quận, không lấy số chuyến trong list. `"Hai Bà Trưng"` có tên dài hơn `"Ba Đình"` và `"Cầu Giấy"`, nên mã cũ chọn sai quận này.

Cài đặt đúng bằng vòng lặp:

```python
def busiest(groups):
    if not groups:
        return None

    busiest_district = None
    max_trips = -1

    for district, codes in groups.items():
        if len(codes) > max_trips:
            busiest_district = district
            max_trips = len(codes)

    return busiest_district
```

Dùng dấu `>` thay vì `>=`: chỉ thay quận được chọn khi số chuyến lớn hơn mức lớn nhất hiện tại. Khi bằng nhau, quận xuất hiện trước được giữ lại.

Nếu dùng `>=`, mỗi lần gặp quận có số chuyến bằng mức lớn nhất, kết quả bị thay thế; cuối cùng sẽ chọn quận đứng **sau cùng** trong nhóm hòa. Quy tắc hòa cần rõ ràng để kết quả điều xe ổn định, dự đoán được và đúng ưu tiên đã thống nhất.

## 5. Độ phức tạp

Gọi `n` là số chuyến và `k` là số quận theo dõi.

- Tạo dict và list rỗng cho `k` quận: O(k).
- Duyệt `n` chuyến: O(n).
- `district in groups`: O(1) trung bình vì `groups` là dict, không phải duyệt tuần tự list `districts`.
- `append` vào list: O(1) khấu hao mỗi lần.
- `setdefault` trên dict: O(1) trung bình mỗi lần.

Vì vậy `group_by_district` có thời gian **O(k + n) trung bình** và bộ nhớ **O(k + n)** tính cả các mã chuyến được lưu. Không nên kiểm tra `district in districts` vì list membership là O(k) mỗi chuyến, khiến tổng thời gian có thể thành O(nk). Kiểm tra `district in groups` vừa trực tiếp vừa tận dụng tra cứu dict.

Hàm `busiest` duyệt các khóa và list tương ứng một lần, thời gian O(k) (hoặc O(k + số khóa "Khác", vẫn là O(k+1))) và bộ nhớ phụ O(1).

## 6. Năm bộ dữ liệu thử và kết quả mong đợi

### Bộ 1 – Không có chuyến

```python
group_by_district([], ["Ba Đình", "Cầu Giấy"])
```

Kết quả:

```python
{"Ba Đình": [], "Cầu Giấy": []}
```

`busiest` trả `"Ba Đình"` vì tất cả cùng 0 chuyến và quận này đứng trước.

### Bộ 2 – Mọi chuyến ở ngoài danh sách

```python
group_by_district(
    [("CX1", "Long Biên"), ("CX2", "Gia Lâm")],
    ["Ba Đình", "Cầu Giấy"]
)
```

Kết quả:

```python
{
    "Ba Đình": [],
    "Cầu Giấy": [],
    "Khác": ["CX1", "CX2"]
}
```

`busiest` trả `"Khác"`.

### Bộ 3 – Danh sách quận theo dõi rỗng

```python
group_by_district(
    [("CX1", "Long Biên"), ("CX2", "Gia Lâm")],
    []
)
```

Kết quả:

```python
{"Khác": ["CX1", "CX2"]}
```

`busiest` trả `"Khác"`. Nếu `groups` thực sự rỗng (`{}`), `busiest` trả `None`.

### Bộ 4 – Hai quận bằng số chuyến

```python
groups = {
    "Ba Đình": ["CX1", "CX2"],
    "Cầu Giấy": ["CX3", "CX4"]
}
```

Kết quả: `busiest(groups)` là `"Ba Đình"` vì đứng trước.

### Bộ 5 – Tên quận dài nhất nhưng ít chuyến nhất

```python
groups = {
    "Quận có tên dài nhất trong danh sách": ["CX1"],
    "Ba Đình": ["CX2", "CX3", "CX4"],
    "Cầu Giấy": ["CX5", "CX6"]
}
```

Kết quả: `busiest(groups)` là `"Ba Đình"` vì có 3 chuyến, không phụ thuộc độ dài tên.

## 7. Thứ tự khóa của dict

Dict trong Python giữ thứ tự thêm khóa (insertion order).

- Các quận theo dõi được tạo trước theo đúng thứ tự trong `districts`.
- `"Khác"` chỉ được thêm khi gặp chuyến ngoài danh sách đầu tiên.
- Vì `"Khác"` chưa tồn tại trước đó và chỉ được thêm trong lúc duyệt chuyến, nó nằm sau các quận theo dõi.
- Những lần thêm chuyến ngoài tiếp theo chỉ cập nhật list của khóa `"Khác"`, không tạo lại khóa và không đổi vị trí của khóa.

Do đó không cần sắp xếp dict; thứ tự kết quả đã đúng đặc tả.

## 8. Kết luận sửa lỗi

- Thay `dict.fromkeys(districts, [])` bằng `{district: [] for district in districts}` để tách list.
- Thay phép gán ghi đè `"Khác"` bằng `groups.setdefault("Khác", []).append(code)`.
- Thay `max(groups, key=len)` bằng vòng lặp so sánh `len(codes)` và chỉ cập nhật khi dùng `>`.
- Giữ nguyên tên hàm, tham số và khóa `"Khác"`.

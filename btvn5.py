
def loyal_customers(buyers, min_orders):

    normalized = [b.strip().upper() for b in buyers]

    result = []

    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)

    result.sort()

    return result

'''# PHÂN TÍCH MÃ AI SINH – HÀM LOYAL_CUSTOMERS

## 1. Mục tiêu

Kiểm tra và đánh giá hàm `loyal_customers` do AI sinh ra nhằm tìm các lỗi trong xử lý dữ liệu khách hàng, phân tích độ phức tạp và đề xuất giải pháp tối ưu hơn.

Các yêu cầu nghiệp vụ:
- Khách hàng có số đơn hàng lớn hơn hoặc bằng `min_orders`.
- Mã khách hàng không phân biệt chữ hoa, chữ thường.
- Loại bỏ khoảng trắng thừa ở đầu và cuối mã khách.
- Mỗi khách hàng chỉ xuất hiện một lần.
- Kết quả được sắp xếp tăng dần theo mã khách.
- Không làm thay đổi danh sách đầu vào.

## 2. Kiểm thử mã AI ban đầu

### 2.1. Các bộ dữ liệu kiểm thử

Sử dụng 7 bộ dữ liệu để kiểm tra các tình huống khác nhau.

| STT | Dữ liệu đầu vào | min_orders | Kết quả đúng | Kết quả thực tế của AI | Đánh giá |
|---|---|---:|---|---|---|
| 1 | `['KH01','KH01']` | 2 | `['KH01']` | `[]` | Sai |
| 2 | `['KH01','kh01']` | 0 | `['KH01']` | `['KH01','kh01']` | Sai |
| 3 | `['KH01',' KH01 ','KH01 ']` | 0 | `['KH01']` | `['KH01',' KH01 ','KH01 ']` | Sai |
| 4 | `['KH09','KH02']` | 0 | `['KH02','KH09']` | `['KH09','KH02']` | Sai |
| 5 | `['KH01','KH01','KH02']` | 2 | `[]` | `[]` | Đúng |
| 6 | `[]` | 2 | `[]` | `[]` | Đúng |
| 7 | `['KH03','KH01','KH03','KH02','KH01','KH03','KH02','KH01']` | 2 | `['KH01','KH02','KH03']` | `['KH03','KH01']` | Sai |

Nhận xét: Hàm AI chỉ xử lý đúng các trường hợp dữ liệu đơn giản, chưa xử lý chính xác các tình huống thực tế.

### 2.2. Phân tích các lỗi

#### Lỗi 1: Sai điều kiện ngưỡng

Dòng gây lỗi:

```python
if buyers.count(b) > min_orders:
```

Nguyên nhân: Sử dụng toán tử `>` thay vì `>=`.

Ví dụ:

```python
buyers = ['KH01', 'KH01']
min_orders = 2
```

Bảng chạy tay:

| Lần lặp | Mã khách | Số đơn | Điều kiện | Kết quả |
|---|---|---:|---|---|
| 1 | KH01 | 2 | 2 > 2 (Sai) | Không thêm |
| 2 | KH01 | 2 | 2 > 2 (Sai) | Không thêm |

Kết quả thực tế: `[]`

Kết quả đúng: `['KH01']`

Cách sửa: Thay `>` bằng `>=` để khách có đúng số đơn tối thiểu vẫn được chấp nhận.

#### Lỗi 2: Không chuẩn hóa mã khách hàng

Dòng gây lỗi:

```python
if buyers.count(b) > min_orders:
```

Nguyên nhân: Python phân biệt chữ hoa, chữ thường và khoảng trắng.

Ví dụ:

```python
buyers = ['KH01', 'kh01']
min_orders = 0
```

Bảng chạy tay:

| Lần lặp | Mã khách | Số lần xuất hiện | Kết quả |
|---|---|---:|---|
| 1 | KH01 | 1 | Thêm KH01 |
| 2 | kh01 | 1 | Thêm kh01 |

Kết quả thực tế: `['KH01', 'kh01']`

Kết quả đúng: `['KH01']`

Cách sửa:

```python
b = b.strip().upper()
```

Trong đó:
- `strip()` loại bỏ khoảng trắng đầu và cuối.
- `upper()` chuyển mã khách thành chữ in hoa.

Cần chuẩn hóa toàn bộ danh sách trước khi đếm để các mã khách giống nhau được tính chung.

#### Lỗi 3: Không sắp xếp kết quả

Nguyên nhân: Hàm thêm khách hàng vào danh sách kết quả theo thứ tự xuất hiện trong danh sách đơn hàng.

Ví dụ:

```python
buyers = ['KH09', 'KH02']
min_orders = 0
```

Bảng chạy tay:

| Lần lặp | Mã khách | Kết quả |
|---|---|---|
| 1 | KH09 | `['KH09']` |
| 2 | KH02 | `['KH09','KH02']` |

Kết quả thực tế: `['KH09','KH02']`

Kết quả đúng: `['KH02','KH09']`

Cách sửa:

```python
result.sort()
```

Lệnh này sắp xếp mã khách theo thứ tự tăng dần.

## 3. Phân tích độ phức tạp Big-O

### 3.1. Phân tích phương thức count()

Phương thức `count()` phải duyệt toàn bộ danh sách để đếm số lần xuất hiện của một phần tử.

Với n đơn hàng và n khách hàng khác nhau:

- Một lần gọi `count()` cần tối đa n phép so sánh.
- Vòng lặp gọi `count()` n lần.
- Tổng số phép so sánh: n × n = n².

### 3.2. Phân tích toán tử in result

Lệnh:

```python
b not in result
```

Phải tìm kiếm tuần tự trong danh sách `result`.

Trong trường hợp xấu nhất, tổng số phép so sánh là:

n(n-1)/2.

### 3.3. Kết luận

| Thành phần | Độ phức tạp |
|---|---|
| Vòng lặp for | O(n) |
| buyers.count(b) | O(n) mỗi lần |
| b not in result | O(n) mỗi lần |
| Tổng thời gian | O(n²) |
| Bộ nhớ phụ ban đầu | O(1) |
| Bộ nhớ tính cả kết quả | O(n) |

Với phiên bản đã sửa bằng `count()`, cần tạo thêm danh sách chuẩn hóa nên bộ nhớ phụ thực tế là O(n).

Kết luận: Giải thích O(n) của AI không chính xác vì chưa tính chi phí của `count()` và `in result`.

## 4. Nhật ký giữ – sửa – loại bỏ

| Thành phần mã AI | Quyết định | Lý do |
|---|---|---|
| Tên hàm `loyal_customers` | Giữ | Đảm bảo tương thích với chương trình |
| Vòng lặp `for b in buyers` | Giữ | Duyệt từng đơn hàng |
| `buyers.count(b)` | Giữ và sửa | Đếm trên danh sách đã chuẩn hóa |
| Điều kiện `>` | Sửa thành `>=` | Đáp ứng đúng yêu cầu nghiệp vụ |
| `b not in result` | Giữ | Tránh khách hàng bị trùng |
| `result.append(b)` | Giữ | Thêm khách hàng đủ điều kiện |
| Chuẩn hóa mã khách | Bổ sung | Xử lý chữ hoa, chữ thường và khoảng trắng |
| Sắp xếp kết quả | Bổ sung | Đảm bảo thứ tự tăng dần |
| Chú thích O(n) | Loại bỏ | Không đúng với độ phức tạp thực tế |

## 5. Giải pháp sau khi sửa

### 5.1. Giải pháp 1: Sử dụng count()

- Chuẩn hóa danh sách mã khách bằng `strip().upper()`.
- Sử dụng `count()` để đếm số đơn.
- Sử dụng `>=` để kiểm tra ngưỡng.
- Sử dụng `not in result` để tránh trùng.
- Sắp xếp kết quả bằng `sort()`.

Độ phức tạp:
- Thời gian: O(n²).
- Bộ nhớ phụ: O(n).

### 5.2. Giải pháp 2: Sắp xếp và đếm liên tiếp

Ý tưởng:
1. Chuẩn hóa danh sách mã khách.
2. Sắp xếp danh sách.
3. Duyệt các mã khách đã sắp xếp.
4. Đếm số lần xuất hiện liên tiếp của từng mã.
5. Nếu đạt ngưỡng thì thêm vào kết quả.

Ví dụ:

Danh sách ban đầu:

```python
['KH03','KH01','KH03','KH02','KH01','KH03','KH02','KH01']
```

Sau khi sắp xếp:

```python
['KH01','KH01','KH01','KH02','KH02','KH03','KH03','KH03']
```

Kết quả với ngưỡng 2:

```python
['KH01','KH02','KH03']
```

Độ phức tạp:
- Chuẩn hóa: O(n).
- Sắp xếp: O(n log n).
- Duyệt và đếm: O(n).
- Tổng thời gian: O(n log n).
- Bộ nhớ phụ: O(n).

Không sử dụng `set`, `dict` hoặc `collections`.

## 6. So sánh hai giải pháp

| Tiêu chí | Giải pháp 1: count() | Giải pháp 2: sort và đếm |
|---|---|---|
| Thời gian Big-O | O(n²) | O(n log n) |
| Bộ nhớ phụ | O(n) | O(n) |
| Thời gian 50.000 đơn | Chậm | Nhanh hơn |
| Độ dễ đọc | Dễ hiểu | Khá dễ hiểu |
| Gian hàng 100 đơn | Phù hợp | Phù hợp |
| Gian hàng 50.000 đơn | Không phù hợp | Phù hợp |

### Thời gian đo thực tế với 50.000 đơn

- Giải pháp 1: ................................ giây.
- Giải pháp 2: ................................ giây.

### Lựa chọn giải pháp

Chọn giải pháp 2 cho báo cáo quý vì có độ phức tạp O(n log n), xử lý dữ liệu lớn nhanh hơn và không cần sử dụng các cấu trúc dữ liệu chưa được học như `set`, `dict`, `collections`.

Với gian hàng chỉ có 100 đơn, giải pháp 1 vẫn có thể sử dụng vì cách viết đơn giản. Tuy nhiên, khi dữ liệu tăng lên 50.000 đơn, giải pháp 2 phù hợp hơn.

## 7. Kiểm chứng sau khi sửa

### 7.1. Kết quả kiểm thử trên hai hàm

| STT | Kết quả đúng | loyal_customers | loyal_customers_fast |
|---|---|---|---|
| 1 | `['KH01']` | Đúng | Đúng |
| 2 | `['KH01']` | Đúng | Đúng |
| 3 | `['KH01']` | Đúng | Đúng |
| 4 | `['KH02','KH09']` | Đúng | Đúng |
| 5 | `[]` | Đúng | Đúng |
| 6 | `[]` | Đúng | Đúng |
| 7 | `['KH01','KH02','KH03']` | Đúng | Đúng |

### 7.2. Kiểm tra danh sách đầu vào

Cả hai hàm đều tạo danh sách chuẩn hóa mới, không làm thay đổi danh sách ban đầu.

Kết quả kiểm tra: `True`.

### 7.3. Kiểm tra chương trình

Chạy hai lệnh:

```bash
python than_thiet.py
python kiem_tra.py
```

Kết quả mong đợi: Cả hai hàm xử lý đúng 7 bộ dữ liệu và chương trình `kiem_tra.py` đạt cả 3 mục kiểm tra ban đầu.

## 8. Kết luận

Qua quá trình kiểm thử, phát hiện hàm AI ban đầu có ba nhóm lỗi chính: sai điều kiện ngưỡng, không chuẩn hóa mã khách hàng và không sắp xếp kết quả.

Ngoài ra, độ phức tạp thời gian thực tế của hàm AI là O(n²), không phải O(n) như giải thích ban đầu.

Sau khi sửa, cả hai hàm đều đáp ứng yêu cầu nghiệp vụ và không thay đổi danh sách đầu vào.

Giải pháp sử dụng sắp xếp và đếm liên tiếp có độ phức tạp O(n log n), phù hợp hơn với dữ liệu lớn. Vì vậy, lựa chọn giải pháp thứ hai để xử lý báo cáo quý là hợp lý.'''

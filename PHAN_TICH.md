# Phân tích và thiết kế bảng giá Bách Hóa Xanh

## 1. Input / Output

Chương trình nhận dữ liệu bàn phím dưới dạng chuỗi. Trong bảng gốc, mỗi mặt hàng là một cặp `[tên, giá]` với tên kiểu `str` và giá kiểu `int`, tính bằng đồng/kg.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Phím `1` | In đủ các dòng theo giá tăng dần. Dòng đầu của mẫu là `1. Hành lá - 8000 đ/kg`. | Nếu trùng giá, xét tên. Bảng rỗng thì không có dòng nào. Thứ tự nhập vẫn giữ nguyên. |
| 2. Thêm mặt hàng | Phím `2`, tên và giá (hai chuỗi) | Nhập ` Bí đỏ ` và `15000` sẽ in `Đã thêm Bí đỏ`. Món mới nằm cuối bảng gốc. | Tên trống hoặc giá sai bị từ chối. Thêm `hành lá` sẽ báo `Lỗi: Mặt hàng đã có: hành lá`. |
| 3. Đổi giá | Phím `3`, tên và giá mới (hai chuỗi) | Nhập `cà chua` và `7000` sẽ in `Đã đổi giá Cà chua: 25000 -> 7000`. | Kiểm tra tên trống và giá sai như khi thêm. Tên chưa có sẽ báo, ví dụ `Lỗi: Không có mặt hàng Bắp cải`. |
| 4. Xem k món rẻ nhất | Phím `4`, số lượng (chuỗi biểu diễn số nguyên) | Với mẫu ban đầu, `k = 2` in hai dòng Hành lá và Cải ngọt. Sau khi đổi giá Cà chua còn 7000, hai dòng là Cà chua và Hành lá. | Khi có 5 món, nhập `0`, `6`, `-1`, `1.5`, chữ hoặc chuỗi rỗng đều báo `Lỗi: Số mặt hàng phải từ 1 đến 5`. Giới hạn tăng lên 6 sau khi thêm Bí đỏ. |
| 5. Thoát | Phím `5` | Nếu đã thêm Bí đỏ, in `Đang có 6 mặt hàng. Tạm biệt!` rồi kết thúc. | Thao tác thêm thất bại không làm tăng số món. |

**Kiểm tra dữ liệu**

- Khi tìm tên, dùng `strip()` rồi `casefold()`. Vì vậy ` HÀNH LÁ ` và `Hành lá` cùng chỉ một món. Khi hiển thị, giữ cách viết đã lưu. Nếu tên chỉ gồm khoảng trắng, in `Lỗi: Tên mặt hàng không được để trống`.
- Chấp nhận cả hai mốc `1000` và `500000`. Với `999`, `500001`, `12.5`, `-2000`, `abc` hoặc chuỗi rỗng, in `Lỗi: Giá phải là số nguyên từ 1000 đến 500000`. Chỉ thêm hoặc ghi đè giá sau khi kiểm tra thành công.
- Nếu cùng giá 20000, ba món Xà lách, Bầu, Mướp luôn hiện theo thứ tự Bầu, Mướp, Xà lách. Xem lại không làm thay đổi dữ liệu kho.
- Phím ngoài menu hoặc chuỗi rỗng làm chương trình in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu.

## 2. Luồng chương trình

1. Gọi `make_items()` một lần trước vòng lặp để lấy 5 mặt hàng theo thứ tự nhập.
2. Gọi `show_menu()`, đọc lựa chọn và bỏ khoảng trắng hai đầu.
3. Với lựa chọn 1, gọi `sort_by_price(items)` rồi in bằng `show_rows()`. Với lựa chọn 4, đọc thêm `k`, gọi `cheapest(items, k_text)` rồi in các dòng được chọn.
4. Với lựa chọn 2 hoặc 3, đọc tên và giá. Hàm `find_index` trả về chỉ số của món hoặc `-1` nếu không tìm thấy. `add_item` chỉ thêm tên mới. `update_price` chỉ sửa giá ở đúng vị trí của tên đã có.
5. Khi hàm nghiệp vụ báo `ValueError`, menu in `Lỗi: ` kèm thông báo rồi quay lại bước 2. Sau thao tác thành công cũng quay lại bước 2 để đọc lựa chọn mới.
6. Với lựa chọn 5, in số mặt hàng hiện tại bằng `len(items)` và thoát. Nếu phím sai, báo lỗi menu và quay lại bước 2.

## 3. Selection sort trên bản chép

### Giải thuật

- **B1.** Chép riêng từng cặp bằng `rows = [item.copy() for item in items]`. Tạo khóa `(giá, tên đã chuẩn hóa)` cho mỗi dòng. Python so sánh giá trước và chỉ xét tên khi giá bằng nhau.
- **B2.** Đặt `n = len(rows)`. Khi xem cả bảng, cần tối đa `n − 1` lượt. Khi chỉ lấy k món, dừng sau `min(k, n − 1)` lượt. List rỗng và list một món đều không cần lượt nào.
- **B3.** Ở lượt có chỉ số `i`, đặt `min_index = i`. Duyệt `j` từ `i + 1` đến `n − 1`.
- **B4.** Nếu `keys[j] < keys[min_index]`, cập nhật `min_index = j`. Duyệt hết phần còn lại để chắc chắn đã tìm được khóa nhỏ nhất.
- **B5.** Nếu `min_index != i`, hoán đổi hai dòng tương ứng và hoán đổi cả hai khóa để mỗi khóa vẫn đi cùng mặt hàng của nó.
- **B6.** Lúc này `i + 1` món đầu đã đúng thứ tự. Sang lượt tiếp theo hoặc trả phần đầu cần hiển thị khi đã đủ lượt.

### Lưu đồ

Trong lưu đồ, `count` bằng `n` khi xem cả bảng hoặc bằng `k` khi xem khuyến mãi.

```mermaid
flowchart TD
    A(["Bắt đầu"]) --> B["Chép từng cặp, tạo khóa, đặt i = 0"]
    B --> C{"i < count và i < n − 1?"}
    C -->|Không| D(["Trả về count dòng đầu"])
    C -->|Có| E["min_index = i, j = i + 1"]
    E --> F{"j < n?"}
    F -->|Có| G{"Khóa tại j nhỏ hơn khóa tại min_index?"}
    G -->|Có| H["min_index = j"]
    G -->|Không| I["j = j + 1"]
    H --> I
    I --> F
    F -->|Không| J["Đổi hai dòng và hai khóa nếu min_index khác i"]
    J --> K["i = i + 1"]
    K --> C
```

### Chạy tay với 5 mặt hàng mẫu

Chỉ số tính từ 0. Mỗi mục trong bảng ghi tên kèm giá theo nghìn đồng/kg. Các vị trí trong cột đổi chỗ được tính ngay trước khi hoán đổi.

| Lượt | Vị trí đổi chỗ | List trên bản chép sau lượt |
|---|---|---|
| Ban đầu | Chưa đổi | Cải ngọt (18), Cà chua (25), Hành lá (8), Khoai tây (32), Cà rốt (22) |
| 1 | 0 và 2 | **Hành lá (8)**, Cà chua (25), Cải ngọt (18), Khoai tây (32), Cà rốt (22) |
| 2 | 1 và 2 | Hành lá (8), **Cải ngọt (18)**, Cà chua (25), Khoai tây (32), Cà rốt (22) |
| 3 | 2 và 4 | Hành lá (8), Cải ngọt (18), **Cà rốt (22)**, Khoai tây (32), Cà chua (25) |
| 4 | 3 và 4 | Hành lá (8), Cải ngọt (18), Cà rốt (22), **Cà chua (25)**, Khoai tây (32) |

Nếu chỉ chọn 2 món rẻ nhất, có thể dừng ngay sau lượt 2. Khi xem cả bảng, sau lượt 4 chỉ còn Khoai tây nên món này đã nằm đúng vị trí cuối.

## 4. Số phép so sánh

Một phép so sánh được tính mỗi lần kiểm tra `keys[j] < keys[min_index]`. Lượt đầu so với `n − 1` khóa, lượt sau so với `n − 2` khóa, tiếp tục tới khi còn 1 phép so. Tổng là **`n(n − 1)/2`**.

| Trường hợp | Phép tính | Số lần so khóa |
|---|---|---:|
| Xếp đủ 5 món | 4 + 3 + 2 + 1 | 10 |
| Lấy 2 trong 5 món | 4 + 3 | 7 |
| Xếp đủ 2.000 món | 2.000 × 1.999 / 2 | 1.999.000 |

Ngay cả khi bảng đã gần xếp xong, món rẻ nhất trong phần chưa chọn vẫn có thể nằm ở cuối. Mỗi lượt phải duyệt hết phần này. Số lần đổi chỗ có thể giảm, còn số lần so khóa giữ nguyên.

Với tên có độ dài giới hạn, xếp cả bảng tốn O(n²) thời gian. Chọn k món tốn O(nk) thời gian với `1 ≤ k ≤ n`. Bản chép và danh sách khóa dùng O(n) bộ nhớ phụ. Khi chạy thử, 2.000 mặt hàng xếp xong trong khoảng 0,10 giây trên máy kiểm thử, dưới giới hạn 3 giây.

## 5. Chép từng cặp

Nếu chỉ dùng `rows = items.copy()`, hai list ngoài có thứ tự độc lập nhưng vẫn dùng chung từng cặp bên trong. Đổi giá bằng `items[index][1] = new_price` sẽ làm cả bảng đã lấy trước đó thay đổi theo. Khi đó giá hiển thị có thể sai thứ tự dù không hề gọi lại chức năng xem.

Ví dụ, lấy bảng đã xếp rồi đổi giá Cà chua từ 25000 xuống 7000.

| Cách chép | Cà chua trên bảng đã lấy trước khi đổi giá | Cà chua khi xem lại |
|---|---|---|
| Chỉ chép list ngoài | Dòng 4 bị đổi thành 7000, nằm sau Cà rốt giá 22000 | Dòng 1, giá 7000 |
| Chép riêng từng cặp | Dòng 4 vẫn có giá 25000 | Dòng 1, giá 7000 |

Tên là chuỗi và giá là số nguyên, cả hai đều bất biến nên chép riêng từng cặp đã đủ. Bảng gốc vẫn giữ Cà chua ở vị trí nhập thứ hai. Chỉ giá tại vị trí đó được cập nhật.

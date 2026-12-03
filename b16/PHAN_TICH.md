# PHAN_TICH.md — Đếm số cách chọn ô quà

## 1. Phân tích Input/Output

Các hàm đếm nhận hai số nguyên `n` (tổng số hộp) và `k` (số hộp cần chọn).

| Hàm | Input | Output thường | Trường hợp biên / không hợp lệ |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n`, `k`: số nguyên | Số cách chọn, là số nguyên không âm | `k < 0` hoặc `k > n` trả `0`; `k == 0` hoặc `k == n` trả `1` |
| `choose_count_v2(n, k)` | `n`, `k`: số nguyên | Cùng kết quả với v1 | Cùng quy tắc biên như v1 |
| `prize_message(n, k)` | `n`, `k`: số nguyên | Chuỗi thông báo số cách chọn | Nếu `n <= 0` hoặc `k <= 0`: thông báo dữ liệu sai; nếu `k > n`: thông báo không đủ hộp |

Ví dụ: `choose_count_v1(5, 2)` và `choose_count_v2(5, 2)` đều trả `10`; `choose_count_v1(4, 6)` và `choose_count_v2(4, 6)` trả `0`.

Các bẫy nghiệp vụ:
1. **Chọn hết / không chọn:** `C(n,n) = 1`, `C(n,0) = 1`.
2. **k ngoài khoảng:** `k < 0` hoặc `k > n` thì hai hàm đếm trả `0`. Riêng `prize_message` xử lý `k > n` bằng thông báo “Không đủ ô”.
3. **Dữ liệu trò chơi sai:** `n <= 0` hoặc `k <= 0` thì `prize_message` trả `"Dữ liệu trò chơi không hợp lệ."` (dù hàm đếm vẫn tuân theo định nghĩa toán học và quy tắc k ngoài khoảng).
4. **Số rất lớn:** kết quả là số nguyên Python độ chính xác tùy ý; thuật toán v2 chỉ dùng phép nhân và chia nguyên `//`, không chuyển qua số thực.
5. **Bản đồ lớn:** `prize_message` dùng v2, tránh cây đệ quy bùng nổ và không gặp `RecursionError` với `n=300`.

## 2. Hai giải pháp đếm

### Giải pháp 1 — Đệ quy theo quy tắc Pascal (`choose_count_v1`)

Ý tưởng: xét hộp cuối cùng. Nếu chọn hộp đó thì còn `k-1` hộp cần chọn trong `n-1` hộp; nếu không chọn thì cần chọn `k` hộp trong `n-1` hộp. Cộng hai trường hợp lại theo công thức `C(n,k) = C(n-1,k-1) + C(n-1,k)`.

Mã giả:

```text
choose_count_v1(n, k):
    nếu k < 0 hoặc k > n: trả 0
    nếu k = 0 hoặc k = n: trả 1
    trả choose_count_v1(n-1, k-1)
       + choose_count_v1(n-1, k)
```

**Ba câu hỏi Lesson 01**
1. Trường hợp cơ sở: `k < 0` hoặc `k > n` trả 0; `k == 0` hoặc `k == n` trả 1.
2. Phần ghép: cộng số cách của hai bài toán con “chọn hộp cuối” và “không chọn hộp cuối”.
3. Tiến về cơ sở: mỗi lần gọi giảm `n` đi 1; cuối cùng `k` sẽ bằng 0, bằng `n`, hoặc vượt miền hợp lệ.

Độ sâu call stack lớn nhất là `O(n)` (tối đa tuyến tính theo số hộp; với đầu vào hợp lệ, một nhánh có thể đi qua nhiều nhất `n` mức). Thời gian xấu nhất `O(2^n)` do nhiều nhánh và tính lặp lại các bài toán con.

### Giải pháp 2 — Công thức nhân-chia nguyên (`choose_count_v2`)

Ý tưởng: dùng tính đối xứng `C(n,k) = C(n,n-k)` để chọn số bước nhỏ hơn. Sau đó tính lần lượt `C(n-k+i, i)` bằng công thức `result = result * (n-k+i) // i`; mỗi bước giữ kết quả nguyên chính xác, không cần giai thừa và không dùng số thực.

Mã giả:

```text
choose_count_v2(n, k):
    nếu k < 0 hoặc k > n: trả 0
    k = min(k, n-k)
    result = 1
    với i từ 1 đến k:
        result = result * (n-k+i) // i
    trả result
```

Đây là giải pháp lặp, không có call stack đệ quy. Thời gian `O(min(k,n-k))`, bộ nhớ phụ `O(1)`. Phép chia từng bước là chia hết trong công thức tổ hợp, nên số nguyên không bị sai số làm tròn.

## 3. Đo thời gian bằng `timeit`

Môi trường đo:
- Python **3.13.5**
- Hệ điều hành / nền tảng: **Linux-6.18.64-x86_64-with-glibc2.41**
- Máy chạy đo báo **3 CPU logic**; môi trường thực thi là máy Linux x86_64 dùng chung, không có thông tin model CPU cụ thể.
- Với v1: đo 1 lần mỗi cặp vì thuật toán tăng rất nhanh theo n. Với v2: đo 10.000 lần mỗi cặp rồi lấy trung bình mỗi lần. Dùng `timeit`, không tính thời gian khởi động Python.

| n | k=n/2 | v1: thời gian một lần (giây) | v1: số lời gọi | v2: trung bình một lần (giây) |
|---:|---:|---:|---:|---:|
| 16 | 8 | 0.002080767 | 25,739 | 0.000000533 |\n| 18 | 9 | 0.007281557 | 97,239 | 0.000000568 |\n| 20 | 10 | 0.028361409 | 369,511 | 0.000000724 |\n| 22 | 11 | 0.107352810 | 1,410,863 | 0.000001046 |\n
Nhận xét: ở n=22, v1 đã cần hơn một triệu lời gọi trong một lần tính; v2 chỉ cần 11 bước lặp. Số đo v2 rất nhỏ nên có thể dao động theo tải máy và độ phân giải bộ định thời; chênh lệch về số phép tính và xu hướng tăng mới là điểm quan trọng. V1 là bản đối chiếu để học đệ quy, không phù hợp làm hàm phục vụ bản đồ lớn.

## 4. So sánh theo 5 tiêu chí

| Tiêu chí | v1 — Đệ quy Pascal | v2 — Nhân-chia nguyên |
|---|---|---|
| Thời gian (Big-O) | `O(2^n)` | `O(min(k,n-k))` |
| Bộ nhớ phụ, gồm call stack | `O(n)` call stack | `O(1)`, không đệ quy |
| Kết quả đo | Tăng nhanh; n=22 mất khoảng 0,107 giây và 1.410.863 lời gọi trong môi trường đo | n=22 trung bình khoảng 0,000001 giây mỗi lần đo; chỉ 11 vòng lặp |
| Dễ đọc / bảo trì | Rất sát ý tưởng “chọn hoặc không chọn”, dễ giải thích; nhưng tính lặp nhiều | Công thức ngắn, cần hiểu tính đối xứng và phép nhân-chia nguyên; dễ kiểm thử và không có đệ quy sâu |
| Phù hợp bối cảnh | Chỉ phù hợp minh họa với n nhỏ; không phù hợp 300 chọn 150 | Phù hợp; tính nhanh, chính xác số nguyên và đáp ứng giới hạn 2 giây |

**Lựa chọn:** `prize_message` dùng `choose_count_v2`. Lý do: nghiệp vụ cần kết quả trong 2 giây cho 300 chọn 150; v1 có thời gian tăng theo hàm mũ, còn v2 chỉ cần tối đa 150 bước nhân-chia nguyên, bộ nhớ phụ hằng số và không có nguy cơ `RecursionError`. V1 vẫn được giữ làm giải pháp thứ nhất để so sánh và chứng minh hai cách cho cùng kết quả.

## 5. Chạy tay với 5 hộp chọn 2

### 5.1. v1 — Cây lời gọi đệ quy

Quy ước `C(n,k)` là số cách chọn k hộp từ n hộp. Cây lời gọi (các nhánh trái là chọn hộp cuối; nhánh phải là không chọn):

```text
C(5,2)
├── C(4,1)
│   ├── C(3,0) = 1
│   └── C(3,1)
│       ├── C(2,0) = 1
│       └── C(2,1)
│           ├── C(1,0) = 1
│           └── C(1,1) = 1
│       => C(2,1) = 2
│   => C(3,1) = 3
│   => C(4,1) = 4
└── C(4,2)
    ├── C(3,1) = 3   [bài toán con này đã tính ở nhánh trái]
    └── C(3,2)
        ├── C(2,1) = 2   [bài toán con này đã tính ở nhánh trái]
        └── C(2,2) = 1
    => C(3,2) = 3
    => C(4,2) = 6
=> C(5,2) = 4 + 6 = 10
```

Các bài toán con bị tính lặp: `C(3,1)` được gọi hai lần; `C(2,1)` cũng được gọi lại trong nhánh `C(3,2)`. Vì không có memoization, mỗi lần gọi đều tính lại từ đầu. Tổng cộng **19 lời gọi hàm** cho `C(5,2)` (tính cả nút gốc và các nút cơ sở).

### 5.2. v2 — Tính tuần tự bằng nhân-chia nguyên

Với `n=5`, `k=2`, sau đối xứng vẫn có `k=2`.

| Bước | i | Phép tính | result |
|---|---:|---|---:|
| Khởi tạo | — | `result = 1` | 1 |
| 1 | 1 | `1 * (5-2+1) // 1 = 4` | 4 |
| 2 | 2 | `4 * (5-2+2) // 2 = 10` | 10 |

Kết quả cuối cùng là **10**. Không có cây gọi hàm hay bài toán con bị tính lặp; chỉ có **2 vòng lặp** (2 bước cập nhật kết quả).

## 6. Đối chiếu kịch bản chạy thử và kiểm tra

`python chon_qua.py` cho đúng:

```text
Có 10 cách chọn 2 ô trong 5 ô.
Có 1 cách chọn 10 ô trong 10 ô.
Không đủ ô: cần chọn 6 ô nhưng chỉ có 4 ô.
Dữ liệu trò chơi không hợp lệ.
Có 137846528820 cách chọn 20 ô trong 40 ô.
Có 118264581564861424 cách chọn 30 ô trong 60 ô.
```

Tệp kiểm tra được cung cấp chạy đạt **6/6 mục**, gồm ví dụ nhỏ trên cả hai giải pháp, k ngoài khoảng, đối chiếu kết quả ngẫu nhiên, thông báo dữ liệu sai, tốc độ 40/300 hộp và kiểm tra không dùng thư viện tổ hợp có sẵn.

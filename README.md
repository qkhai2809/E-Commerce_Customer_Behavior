# Phân tích hành vi khách hàng trên sàn thương mại điện tử

## Mục lục

1. [Cài đặt](#1-cài-đặt)
2. [Chạy chương trình](#2-chạy-chương-trình)
3. [Cấu trúc thư mục](#3-cấu-trúc-thư-mục)
4. [Quy trình thực hiện và chức năng chính](#4-quy-trình-thực-hiện-và-chức-năng-chính)
5. [Phân tích dữ liệu](#5-phân-tích-dữ-liệu)
6. [Hạn chế](#6-hạn-chế)
7. [Kết luận](#7-kết-luận)

---

## 1. Cài đặt

### Yêu cầu

| Thành phần | Ghi chú |
| --- | --- |
| Hệ điều hành | Windows (project kết nối SQL Server bằng Windows Authentication) |
| Python | 3.11 |
| SQL Server | Bản Express trở lên |
| ODBC Driver | ODBC Driver 18 for SQL Server |
| Trình soạn thảo | VS Code (cài extension Jupyter) hoặc Jupyter Notebook |

### Bước 1: Tạo môi trường và cài thư viện

Tạo môi trường ảo bằng `venv` (có sẵn trong Python) tại thư mục gốc của project:
 
```bash
python -m venv .venv
```
 
Kích hoạt môi trường:
 
```powershell
# PowerShell hoặc CMD
.venv\Scripts\activate
```
 
Khi kích hoạt thành công, đầu dòng lệnh sẽ hiện `(.venv)`. Sau đó cài thư viện:
 
```bash
pip install -r requirements.txt
```

Các thư viện trong `requirements.txt`:

| Thư viện | Dùng để |
| --- | --- |
| `pandas`, `numpy` | Đọc và xử lý dữ liệu dạng bảng |
| `matplotlib`, `seaborn` | Vẽ biểu đồ |
| `adjustText` | Dàn nhãn chữ trên biểu đồ scatter cho khỏi đè lên nhau (Câu 3) |
| `SQLAlchemy`, `pyodbc` | Kết nối Python với SQL Server |
| `ipykernel` | Chạy notebook trong VS Code |
| `openpyxl` | Đọc/ghi file Excel |

### Bước 2: Tải dữ liệu

Tải bộ dữ liệu từ Kaggle tại [đây](https://www.kaggle.com/datasets/datascikhan/e-commerce-sales-and-customer-analytics), giải nén và đặt 4 file CSV vào thư mục `data/raw/`:

```
data/raw/
├── customer_master.csv
├── ecommerce_sales_customer_analytics_150k.csv
├── order_items.csv
└── product_catalog.csv
```

### Bước 3: Kiểm tra kết nối SQL Server

Mặc định, project kết nối tới SQL Server có tên `localhost\SQLEXPRESS02` (khai báo trong `database/connection.py`). Nếu máy dùng tên khác, ví dụ `localhost\SQLEXPRESS`, hãy đặt biến môi trường `SQL_SERVER` trước khi chạy:

```powershell
# PowerShell
$env:SQL_SERVER = "localhost\SQLEXPRESS"
```
---

## 2. Chạy chương trình

Chạy lần lượt 3 bước dưới đây.

### Bước 1: Làm sạch dữ liệu

Mở `Data_preparation/02_data_cleaning.ipynb` và chọn **Run All**. Notebook sẽ tạo ra 4 file dữ liệu sạch trong `data/processed/`.

> Notebook `01_data_exploration.ipynb` dùng để xem qua dữ liệu thô trước khi làm sạch, không bắt buộc phải chạy.

### Bước 2: Đưa dữ liệu vào SQL Server

Tại thư mục gốc của project, chạy:

```bash
python -m database.pipeline
```

Kết quả khi chạy thành công:

```
=== BẮT ĐẦU GIAI ĐOẠN DATABASE ===
[OK] Database 'E-Commerce_Customer_Behavior' sẵn sàng.
[OK] Table dbo.customers_dim sẵn sàng.
[OK] Table dbo.products_dim sẵn sàng.
[OK] Table dbo.sales_fact sẵn sàng.
[OK] Table dbo.order_bridge sẵn sàng.
Loading customers_dim (25000 dòng)...
Loading products_dim (1175 dòng)...
Loading sales_fact (138116 dòng)...
Loading order_bridge (397569 dòng)...
[OK] Nạp dữ liệu xong.
=== KẾT THÚC GIAI ĐOẠN DATABASE ===
```

Nếu chạy lại khi bảng đã có dữ liệu, chương trình sẽ báo `[SKIP]` và không nạp trùng. Muốn xóa dữ liệu cũ và nạp lại từ đầu thì thêm `--reset`:

```bash
python -m database.pipeline --reset
```

### Bước 3: Chạy phân tích

Mở lần lượt các notebook từ `Analysis/question_1.ipynb` đến `Analysis/question_6.ipynb` và chọn **Run All**. Câu 1–3 đọc trực tiếp file CSV trong `data/processed/`. Câu 4–6 có truy vấn SQL Server, nên cần chạy xong Bước 2 trước.

> **Lưu ý:** Các notebook đọc file theo đường dẫn tính từ thư mục gốc (ví dụ `data/processed/sales_cleaned.csv`). Trong VS Code, thêm dòng `"jupyter.notebookFileRoot": "${workspaceFolder}"` vào `.vscode/settings.json` để notebook luôn chạy từ thư mục gốc.

---

## 3. Cấu trúc thư mục

```
E-Commerce_Customer_Behavior/
├── data/                            # Tự tạo, không có trên GitHub
│   ├── raw/                         # 4 file CSV gốc tải từ Kaggle
│   └── processed/                   # 4 file CSV sau khi làm sạch
├── Data_preparation/
│   ├── 01_data_exploration.ipynb    # Khám phá dữ liệu thô
│   ├── data_cleaning.py             # Các hàm làm sạch dữ liệu
│   └── 02_data_cleaning.ipynb       # Áp dụng các hàm và xuất dữ liệu sạch
├── database/
│   ├── __init__.py
│   ├── connection.py                # Kết nối SQL Server
│   ├── create_db.py                 # Tạo database
│   ├── create_tables.py             # Tạo 4 bảng
│   ├── load_data.py                 # Nạp dữ liệu CSV vào bảng
│   ├── pipeline.py                  # Chạy 3 bước trên bằng một lệnh
│   └── er_diagram.png               # Sơ đồ quan hệ giữa các bảng
├── Analysis/
│   ├── question_1.ipynb             # Câu 1: Khách hàng là ai?
│   ├── question_2.ipynb             # Câu 2: Khách mua bao nhiêu lần, qua kênh nào?
│   ├── question_3.ipynb             # Câu 3: Sản phẩm bán chạy và đánh giá
│   ├── question_4.ipynb             # Câu 4: Giao hàng và mức hài lòng
│   ├── question_5.ipynb             # Câu 5: Khách mới và khách quay lại (2025)
│   └── question_6.ipynb             # Câu 6: Phân khúc nào có lợi nhuận cao?
├── Output_images/                   # Biểu đồ xuất ra từ các câu hỏi
├── requirements.txt                 # Danh sách thư viện
├── .gitignore
└── README.md
```

---

## 4. Quy trình thực hiện và chức năng chính

### Quy trình

```mermaid
flowchart LR
    A["Kaggle<br/>4 file CSV"] --> B["Khám phá dữ liệu<br/>01_data_exploration"]
    B --> C["Làm sạch dữ liệu<br/>data_cleaning.py<br/>02_data_cleaning"]
    C --> D["data/processed"]
    D --> E["database/pipeline.py"]
    E --> F[("SQL Server")]
    D --> G["Phân tích<br/>question_1 → 6"]
    F --> G
    G --> H["Biểu đồ, nhận xét<br/>và đề xuất"]
```

| Bước | Việc làm | Nằm ở |
| --- | --- | --- |
| 1 | Tải dữ liệu từ Kaggle | `data/raw/` |
| 2 | Khám phá dữ liệu: xem kích thước, kiểu dữ liệu, giá trị thiếu và dòng trùng của từng bảng | `01_data_exploration.ipynb` |
| 3 | Viết các hàm làm sạch dữ liệu để dùng lại nhiều lần | `data_cleaning.py` |
| 4 | Áp dụng các hàm để làm sạch 4 bảng, sau đó lưu ra file mới | `02_data_cleaning.ipynb` |
| 5 | Tạo database, tạo bảng và nạp dữ liệu vào SQL Server | `database/` |
| 6 | Phân tích bằng pandas và SQL, vẽ biểu đồ bằng matplotlib/seaborn | `Analysis/` |
| 7 | Viết nhận xét, kết luận và đề xuất cho từng câu hỏi | Cuối mỗi notebook và README này |

### Chức năng chính

#### a. Các hàm làm sạch dữ liệu (`Data_preparation/data_cleaning.py`)

| Hàm | Chức năng |
| --- | --- |
| `standardize_columns` | Chuẩn hóa tên cột: bỏ khoảng trắng, viết thường, thay dấu cách bằng `_` |
| `clean_text_col` | Xóa khoảng trắng thừa ở đầu và cuối các ô chữ |
| `convert_datetime` | Đổi `order_date` sang kiểu ngày (YYYY-MM-DD), `order_time` sang kiểu giờ (HH:MM:SS) |
| `convert_numeric` | Đổi cột sang kiểu số; ô nào không đổi được sẽ thành ô trống |
| `remove_missing` | Xóa dòng bị thiếu ở các cột bắt buộc của từng bảng (mã đơn, mã khách, mã sản phẩm, ...) |
| `remove_duplicate` | Xóa dòng trùng lặp |
| `remove_col` | Xóa các cột không cần dùng |
| `valid` | Kiểm tra nhanh: kích thước bảng, số dòng trùng, số ô trống |
| `saved_file` | Lưu bảng ra file CSV |

#### b. Các class xử lý database (`database/`)

| Class | File | Chức năng |
| --- | --- | --- |
| `DatabaseConnection` | `connection.py` | Lưu thông tin kết nối. Hàm `connect()` trả về kết nối pyodbc để chạy truy vấn, còn `get_engine()` trả về engine SQLAlchemy để nạp dữ liệu |
| `DatabaseCreator` | `create_db.py` | Tạo database nếu chưa có |
| `TableCreator` | `create_tables.py` | Tạo 4 bảng theo đúng thứ tự khóa ngoại (bảng cha trước, bảng con sau). Nếu có lỗi thì hủy toàn bộ thay đổi |
| `DataLoader` | `load_data.py` | Đọc 4 file CSV rồi nạp vào bảng trong một lần. Nếu bảng đã có dữ liệu thì bỏ qua, trừ khi dùng `--reset` |
| `DatabasePipeline` | `pipeline.py` | Gọi lần lượt 3 class trên, chỉ cần gọi `.run()` một lần |

Ví dụ dùng kết nối trong notebook:

```python
import pandas as pd
from Database.connection import DatabaseConnection

db = DatabaseConnection()
con = db.connect()
df = pd.read_sql("SELECT TOP 5 * FROM sales_fact", con)
```

#### c. Thiết kế cơ sở dữ liệu

![Sơ đồ quan hệ giữa các bảng](Database/er_diagram.png)

| Bảng | Mỗi dòng là | Nội dung |
| --- | --- | --- |
| `customers_dim` | 1 khách hàng | Tuổi, giới tính, phân khúc, địa chỉ, chi phí thu hút khách |
| `products_dim` | 1 sản phẩm | Nhóm hàng, thương hiệu, giá bán, giá vốn, điểm đánh giá |
| `sales_fact` | 1 đơn hàng | Ngày đặt, trạng thái, kênh bán, giao hàng, đánh giá, doanh thu, lợi nhuận |
| `order_bridge` | 1 sản phẩm trong 1 đơn | Nối đơn hàng với sản phẩm: số lượng, đơn giá, giảm giá, doanh thu |

Quan hệ giữa các bảng: một khách có nhiều đơn hàng, một đơn hàng có nhiều sản phẩm, và một sản phẩm có thể nằm trong nhiều đơn hàng.

---

## 5. Phân tích dữ liệu

### 5.1. Bài toán

Một sàn thương mại điện tử bán 15 nhóm hàng qua 4 kênh (Mobile App, Website, Marketplace, Social Media) cho khách hàng ở 7 quốc gia. Để lên kế hoạch marketing, doanh nghiệp cần trả lời các câu hỏi sau:

- Khách hàng của mình là ai?
- Họ mua bao nhiêu lần, mua qua kênh nào và mua sản phẩm gì?
- Họ có hài lòng không, nhất là với việc giao hàng?
- Sàn có thu hút được khách mới và giữ được khách cũ không?
- Nhóm khách nào mang lại nhiều lợi nhuận nhất?

Project chia các câu hỏi trên thành 6 câu hỏi phân tích (mục 5.4).

### 5.2. Mô tả dữ liệu

Nguồn: [E-Commerce Sales and Customer Analytics](https://www.kaggle.com/datasets/datascikhan/e-commerce-sales-and-customer-analytics) (Kaggle). Dữ liệu ghi nhận đơn hàng từ 01/01/2021 đến 31/12/2025.

| File | Số dòng × cột | Mỗi dòng là | Thông tin chính |
| --- | --- | --- | --- |
| `customer_master.csv` | 25.000 × 11 | 1 khách hàng | Tuổi, giới tính, phân khúc, quốc gia, khu vực, chi phí thu hút khách |
| `ecommerce_sales_customer_analytics_150k.csv` | 138.116 × 46 | 1 đơn hàng | Ngày đặt, trạng thái, kênh bán, thanh toán, giao hàng, đánh giá, khuyến mãi, doanh thu, lợi nhuận |
| `order_items.csv` | 397.569 × 12 | 1 sản phẩm trong 1 đơn | Số lượng, đơn giá, giảm giá, doanh thu, lợi nhuận |
| `product_catalog.csv` | 1.175 × 9 | 1 sản phẩm | Nhóm hàng, thương hiệu, nhà cung cấp, giá bán, giá vốn, điểm đánh giá |

Một vài con số tổng quan:

- **Khách hàng:** 4 phân khúc (Consumer, Premium, VIP, Business), 5 khu vực (Central, East, North, South, West), 7 quốc gia, trong đó Mỹ chiếm 59,7%.
- **Đơn hàng theo trạng thái:** Completed 113.559 đơn (82,2%), Returned 9.462 (6,9%), Cancelled 8.398 (6,1%), Pending 6.697 (4,8%).
- **Sản phẩm:** 15 nhóm hàng, 117 nhóm con và 144 thương hiệu.


### 5.3. Cách xử lý dữ liệu

**Kết quả khám phá dữ liệu** (`01_data_exploration.ipynb`):

- Không bảng nào có dòng trùng. Mã khách, mã đơn và mã sản phẩm đều không bị lặp.
- Bảng khách hàng, chi tiết đơn và sản phẩm không có ô trống.
- Bảng đơn hàng có ô trống ở một số cột, nhưng đều có lý do:
  - Các cột về giao hàng và đánh giá (`delivery_days`, `customer_rating`, `customer_review`, ...) trống ở 24.557 dòng. Con số này đúng bằng tổng số đơn Returned, Cancelled và Pending (9.462 + 8.398 + 6.697). Đây là các đơn không giao thành công nên không có thông tin giao hàng và đánh giá.
  - `return_status` và `return_reason` chỉ có ở 9.462 đơn bị trả lại.
  - `campaign_name` và `coupon_code` trống ở những đơn không thuộc chiến dịch nào hoặc không dùng mã giảm giá.
- Bảng đơn hàng lặp lại thông tin khách (tên, tuổi, giới tính, phân khúc, địa chỉ) đã có sẵn trong bảng khách hàng.

**Các bước làm sạch** (`02_data_cleaning.ipynb`):

1. **Xóa cột thừa:** bỏ 11 cột khỏi bảng đơn hàng (thông tin khách đã có ở bảng khách hàng, cùng `customer_type` và `warehouse`). Số cột giảm từ 46 xuống 35.
2. **Chuẩn hóa chữ:** đưa tên cột về chữ thường và xóa khoảng trắng thừa trong các cột chữ.
3. **Đổi kiểu dữ liệu:** ngày đặt hàng sang kiểu ngày, giờ đặt hàng sang kiểu giờ, các cột tiền và số lượng sang kiểu số.
4. **Xử lý ô trống:** chỉ xóa những dòng thiếu ở cột bắt buộc. Các ô trống "có lý do" ở trên được giữ nguyên, vì nếu xóa thì sẽ mất luôn các đơn bị hủy hoặc trả lại.
5. **Xóa dòng trùng.**
6. **Kiểm tra lại** bằng hàm `valid()` rồi lưu vào `data/processed/`.

Sau khi làm sạch, không bảng nào bị mất dòng: vẫn là 25.000 khách, 138.116 đơn hàng, 397.569 dòng chi tiết đơn và 1.175 sản phẩm.

**Cách phân tích:**

- Dùng **pandas** để tính toán: `groupby`, `pivot_table`, `crosstab`, `merge`, `pd.cut`.
- Dùng **SQL** để truy vấn: CTE (`WITH`), `ROW_NUMBER()` để tìm đơn đầu tiên của mỗi khách, và `JOIN` giữa các bảng.
- Dùng **matplotlib** và **seaborn** để vẽ biểu đồ.
- Câu 2, 5 và 6 chỉ tính đơn Completed để phản ánh doanh thu thực thu.

### 5.4. Các câu hỏi phân tích

| Câu | Câu hỏi | Dữ liệu dùng | Biểu đồ |
| --- | --- | --- | --- |
| 1 | Khách hàng của sàn là ai? | CSV khách hàng | Biểu đồ vành khuyên, cột chồng, cột nhóm |
| 2 | Khách mua bao nhiêu lần và mua qua kênh nào? | CSV đơn hàng | Thanh ngang, cột chồng |
| 3 | Sản phẩm nào bán chạy? Khách đánh giá thế nào? | CSV chi tiết đơn + sản phẩm | Thanh ngang, scatter |
| 4 | Giao hàng có đúng hẹn không? Ảnh hưởng thế nào đến đánh giá? | CSV đơn hàng + SQL | Cột, boxplot |
| 5 | Năm 2025, sàn có thu hút được khách mới và giữ được khách cũ không? | SQL | Đường, tròn, cột |
| 6 | Phân khúc nào mang lại lợi nhuận cao? | SQL | Đường, thanh ngang |

---

#### Câu 1. Khách hàng của sàn là ai?

**Mục tiêu:** Hiểu cơ cấu khách hàng theo phân khúc, độ tuổi, giới tính và khu vực.

**Cách làm:** Đếm số khách theo phân khúc. Chia tuổi thành 5 nhóm bằng `pd.cut`, sau đó dùng `pd.crosstab` để đếm số khách của từng phân khúc trong mỗi nhóm tuổi, giới tính và khu vực.

![Tỷ lệ khách hàng theo phân khúc](Output_images/output_1.1.png)

![Phân bố phân khúc theo tuổi, giới tính và khu vực](Output_images/output_1.2.png)

**Nhận xét:**

- **Consumer là nhóm đông nhất** với 13.638 khách (54,55%), nhiều hơn cả 3 nhóm còn lại cộng lại. Tiếp theo là Premium với 6.301 khách (25,20%), VIP 2.542 (10,17%) và Business 2.519 (10,08%). Như vậy VIP và Business cộng lại chỉ chiếm khoảng 1/5 tổng số khách.
- **Theo độ tuổi:** nhóm 55+ đông nhất (8.287 khách) và nhóm 18–25 ít nhất (3.509 khách). Tuy nhiên, nhóm 55+ trải dài tới 19 tuổi (56–74), trong khi các nhóm khác chỉ 8–10 tuổi. Nếu tính trung bình mỗi độ tuổi thì các nhóm gần bằng nhau (khoảng 440 khách mỗi tuổi). Tỷ lệ 4 phân khúc trong mọi nhóm tuổi cũng gần như giống nhau.
- **Theo giới tính:** nữ (48,2%) và nam (47,9%) gần bằng nhau, Non-Binary chiếm 3,9%. Cơ cấu phân khúc của nam và nữ không khác biệt.
- **Theo khu vực:** South có nhiều khách nhất (7.996), sau đó là Central (5.358), West (4.750) và East (3.874). North ít nhất (3.022). Số khách ở South gấp khoảng 2,6 lần North.

**Ý nghĩa:** Marketing nên tập trung vào nhóm đông nhất là Consumer và thị trường lớn nhất là South, đồng thời tìm cách đưa khách Consumer và Premium lên VIP. Độ tuổi và giới tính không tạo ra khác biệt lớn, nên không cần chia chiến dịch quá nhỏ theo hai tiêu chí này.

---

#### Câu 2. Khách mua bao nhiêu lần và mua qua kênh nào?

**Mục tiêu:** Xem doanh thu đến từ khách mua một lần hay khách mua nhiều lần, và kênh bán nào mang lại nhiều doanh thu nhất.

**Cách làm:** Chỉ lấy đơn Completed. Dùng `groupby` để đếm số đơn và tổng chi tiêu của từng khách, rồi chia khách thành 2 nhóm: mua 1 lần và mua từ 2 lần trở lên. Dùng `pivot_table` để tính doanh thu theo năm và kênh bán.

![Hành vi mua hàng và doanh thu theo kênh bán](Output_images/output_2.png)

**Nhận xét:**

- **Doanh thu gần như hoàn toàn đến từ khách quay lại.** Trong 24.748 khách có đơn Completed, 23.521 khách (95,04%) mua từ 2 lần trở lên và tạo ra 98,94% doanh thu (\$142,67 triệu trên tổng \$144,2 triệu). Mỗi khách trong nhóm này chi trung bình khoảng \$6.066, gần gấp 5 lần khách chỉ mua 1 lần (khoảng \$1.247).
- **Mobile App luôn dẫn đầu** với tổng \$57,61 triệu trong 5 năm (39,96%), tiếp theo là Website với \$50,33 triệu (34,91%). Hai kênh riêng của sàn chiếm gần 3/4 doanh thu (74,87%). Marketplace (\$21,77 triệu, 15,10%) và Social Media (\$14,46 triệu, 10,03%) chỉ đóng vai trò phụ.
- **Doanh thu không tăng trưởng:** mỗi năm chỉ dao động quanh \$28,6–29,3 triệu trong suốt 5 năm.

**Ý nghĩa:** Giữ chân khách cũ là yếu tố sống còn, nên cần đầu tư vào chương trình khách hàng thân thiết. Ngân sách nên ưu tiên cho Mobile App và Website. Doanh thu đi ngang cho thấy sàn cần tìm thêm động lực tăng trưởng mới.

---

#### Câu 3. Sản phẩm nào bán chạy? Khách đánh giá thế nào?

**Mục tiêu:** Tìm nhóm hàng và thương hiệu mang lại nhiều doanh thu nhất, đồng thời so sánh số lượng bán với điểm đánh giá.

**Cách làm:** Dùng `merge` để nối bảng chi tiết đơn với bảng sản phẩm theo `product_id`. Sau đó `groupby` theo nhóm hàng và thương hiệu để tính tổng doanh thu, tổng số lượng bán và điểm đánh giá trung vị.

![Doanh thu theo nhóm hàng](Output_images/output_3.1.png)

![Top 10 thương hiệu có doanh thu cao nhất](Output_images/output_3.2.png)

![Số lượng bán và điểm đánh giá theo nhóm hàng](Output_images/output_3.3.png)

**Nhận xét:**

- **Doanh thu tập trung vào hàng giá trị cao.** Tổng doanh thu của 15 nhóm hàng khoảng \$192,4 triệu. Electronics dẫn đầu với \$41,1 triệu (21,4%), gấp khoảng 1,6 lần nhóm đứng thứ hai là Jewelry (\$25,6 triệu). Top 3 (Electronics, Jewelry, Home Appliances) chiếm 47,6% doanh thu, trong khi 3 nhóm cuối (Beauty & Personal Care, Grocery, Books & Media) chỉ chiếm 5,5%.
- **Thương hiệu:** Samsung bán chạy nhất (khoảng \$6,92 triệu), tiếp theo là LG (\$6,17 triệu), OnePlus (\$5,08 triệu), Asus (\$4,83 triệu) và HP (\$4,55 triệu). Top 10 chủ yếu là các thương hiệu điện tử, gia dụng và trang sức. Thương hiệu đứng đầu chỉ chiếm khoảng 3,6% tổng doanh thu, nên sàn không phụ thuộc vào một thương hiệu nào.
- **Bán nhiều chưa chắc doanh thu cao.** Sports & Outdoors bán được nhiều sản phẩm nhất (khoảng 64,8 nghìn) nhưng chỉ đứng thứ 5 về doanh thu. Books & Media bán nhiều thứ 2 nhưng doanh thu lại thấp nhất. Ngược lại, Jewelry bán ít thứ 2 (khoảng 48,9 nghìn) nhưng doanh thu đứng thứ 2. Như vậy doanh thu phụ thuộc chủ yếu vào giá bán chứ không phải số lượng.
- **Đánh giá:** điểm trung vị chỉ dao động từ 3,5 đến 4,0. Books & Media và Toys & Games cao nhất (4,0), Home & Kitchen và Home Appliances thấp nhất (3,5). Đáng chú ý là Home Appliances đứng thứ 3 về doanh thu nhưng lại có điểm đánh giá thấp nhất.

**Ý nghĩa:** Nên ưu tiên tồn kho và quảng cáo cho các nhóm hàng giá trị cao. Các nhóm hàng giá rẻ như sách hay thực phẩm có thể dùng để kéo khách hoặc bán kèm. Cần theo dõi chất lượng của Home Appliances.

---

#### Câu 4. Giao hàng có đúng hẹn không? Ảnh hưởng thế nào đến đánh giá?

**Mục tiêu:** Theo dõi tỷ lệ đơn giao trễ qua 5 năm và xem đơn giao trễ có bị khách chấm điểm thấp hơn không.

**Cách làm:** Bỏ các đơn không được giao (`delivery_status` = Cancelled). Gộp Early và On Time thành "đúng giờ", Delayed thành "trễ", rồi đếm số đơn theo năm. Sau đó truy vấn SQL lấy điểm đánh giá và vẽ boxplot theo 3 trạng thái giao hàng.

![Số đơn giao đúng giờ và trễ theo năm](Output_images/output_4.1.png)

![Điểm đánh giá theo trạng thái giao hàng](Output_images/output_4.2.png)

**Nhận xét:**

- **Tỷ lệ giao trễ gần như không đổi.** Mỗi năm có khoảng 19,3 nghìn đơn giao đúng giờ và 3,3–3,4 nghìn đơn giao trễ. Tỷ lệ trễ lần lượt là 15,08% (2021), 15,10% (2022), 14,73% (2023), 14,67% (2024) và 14,78% (2025). Trung bình cứ khoảng 7 đơn thì có 1 đơn bị trễ, và tình hình gần như không cải thiện.
- **Giao càng chậm, điểm càng thấp.** Điểm trung vị của đơn giao sớm (Early) là 4,0, đơn đúng giờ (On Time) là 3,7 và đơn trễ (Delayed) là 3,2. Đơn trễ thấp hơn đơn đúng giờ khoảng 0,5 điểm.
- **Giao hàng không phải yếu tố duy nhất.** Vẫn có đơn giao trễ được chấm điểm cao và đơn giao đúng giờ bị chấm điểm thấp.

**Ý nghĩa:** Cần tìm nguyên nhân giao trễ theo khu vực, đơn vị vận chuyển và kho hàng. Khi đơn bị trễ, nên chủ động báo cho khách và có chính sách bù đắp để giữ mức hài lòng.

---

#### Câu 5. Năm 2025, sàn có thu hút được khách mới và giữ được khách cũ không?

**Mục tiêu:** Đếm số khách mới theo tháng, theo kênh bán và theo khu vực; đếm số khách quay lại theo từng tháng trong năm 2025.

**Cách làm:** Dùng SQL:

- **Khách mới:** dùng `ROW_NUMBER()` (hoặc `MIN(order_date)`) để tìm đơn Completed đầu tiên của mỗi khách. Khách nào có đơn đầu tiên trong năm 2025 là khách mới, và kênh bán của đơn đầu tiên được xem là kênh đã mang khách đó về.
- **Khách quay lại trong một tháng:** khách có mua trong tháng đó và đã có lần mua đầu tiên trước tháng đó.

![Khách mới theo kênh bán và khu vực năm 2025](Output_images/output_5.1.png)

![Khách quay lại theo tháng năm 2025](Output_images/output_5.2.png)

**Nhận xét:**

- **Khách mới rất ít.** Cả năm 2025 chỉ có 399 khách mới, trung bình khoảng 33 khách mỗi tháng, trong khi mỗi tháng có khoảng 1.800 khách quay lại. Khách mới chỉ chiếm khoảng 1–3% số khách mua hàng mỗi tháng.
- **Khách mới giảm, khách cũ tăng.** Số khách mới giảm từ 221 ở nửa đầu năm xuống 178 ở nửa cuối năm (giảm 19,5%), thấp nhất vào tháng 10 với 20 khách. Ngược lại, số lượt khách quay lại tăng 31% (từ 9.253 lên 12.153) và cao nhất vào tháng 12 với 2.639 khách.
- **Theo kênh:** Mobile App (38,8%) và Website (30,6%) mang về gần 70% khách mới, còn Marketplace chỉ 18,5% và Social Media 12,0%.
- **Theo khu vực:** South có nhiều khách mới nhất (30,8%), North ít nhất (11,0%).
- **Mùa cao điểm tháng 11–12 chủ yếu là khách cũ.** Khách quay lại tăng khoảng 57% so với trung bình tháng 1–10, nhưng khách mới chỉ nhích nhẹ lên 32–40 khách mỗi tháng.

**Ý nghĩa:** Sàn giữ khách tốt nhưng thu hút khách mới yếu. Về lâu dài sẽ không đủ khách mới để bù cho khách rời đi. Nên dồn ngân sách thu hút khách mới vào Mobile App và Website, và triển khai chương trình giới thiệu bạn bè vào tháng 11–12, khi khách cũ mua sắm nhiều nhất.

---

#### Câu 6. Phân khúc nào mang lại lợi nhuận cao?

**Mục tiêu:** So sánh lợi nhuận mỗi đơn và hiệu quả của chi phí thu hút khách (mỗi \$1 CAC mang về bao nhiêu \$ lợi nhuận) giữa 4 phân khúc.

**Cách làm:** Truy vấn SQL lấy lợi nhuận của các đơn Completed rồi nối với phân khúc của khách, sau đó tính lợi nhuận trung vị mỗi đơn theo từng năm. Hiệu quả chi phí được tính bằng tổng lợi nhuận chia cho tổng CAC của từng phân khúc.

![Lợi nhuận trung vị mỗi đơn theo phân khúc](Output_images/output_6.1.png)

![Lợi nhuận trên mỗi \$1 chi phí thu hút khách](Output_images/output_6.2.png)

**Nhận xét:**

- **Consumer ổn định nhất.** Lợi nhuận trung vị mỗi đơn của nhóm này luôn ở mức \$404–412 trong suốt 5 năm. Consumer cũng đóng góp khoảng 57% tổng lợi nhuận (\$33,9 triệu).
- **Premium và VIP thấp hơn kỳ vọng.** Dù là hai nhóm "cao cấp", lợi nhuận mỗi đơn của họ lại thấp nhất, chỉ khoảng \$360 vào năm 2025.
- **Business đang đi xuống.** Lợi nhuận mỗi đơn giảm từ \$417 (2021) xuống \$390 (2025), tức giảm 6,6%.
- **Chi phí thu hút không phải vấn đề.** Mỗi \$1 CAC mang về \$58,8 lợi nhuận với Consumer, \$57,5 với Business, \$53,9 với VIP và \$53,1 với Premium. Các phân khúc chỉ chênh nhau khoảng 11%, nên khác biệt chính nằm ở giá trị mỗi khách mang lại.

**Ý nghĩa:** Tiếp tục mở rộng Consumer. Cần xem lại ưu đãi và mức giảm giá của Premium và VIP, vì các đặc quyền "cao cấp" có thể đang làm giảm lợi nhuận. Với Business, cần tìm nguyên nhân khiến lợi nhuận mỗi đơn giảm dần.

---

## 6. Hạn chế

- **Dữ liệu mô phỏng:** tên sản phẩm (ví dụ "Apple Sharable bifurcated algorithm Smartphones") và tên thành phố có dấu hiệu được sinh tự động. Nhiều chỉ số cũng đều một cách bất thường, chẳng hạn doanh thu mỗi năm gần như bằng nhau, hay tỷ lệ phân khúc giống nhau ở mọi nhóm tuổi. Vì vậy kết quả mang tính luyện tập: các so sánh tương đối (nhóm nào cao hơn, tăng hay giảm) đáng tin hơn con số tuyệt đối.

- **Nhiều loại tiền tệ:** đơn hàng dùng 7 loại tiền (USD chiếm khoảng 60%), nhưng project cộng thẳng các số tiền và coi tất cả là \$. Nếu dữ liệu gốc chưa được quy đổi thì tổng doanh thu và lợi nhuận sẽ bị lệch.

- **Mới dừng ở thống kê mô tả:** project mới đếm, tính tổng, tính trung vị và vẽ biểu đồ, chưa dùng kiểm định thống kê. Ví dụ, Câu 4 mới cho thấy đơn trễ đi kèm với điểm đánh giá thấp hơn, chứ chưa chứng minh được giao trễ là nguyên nhân.

- **Thiếu một số thông tin:** dữ liệu không có số lượt đánh giá của mỗi sản phẩm và không có chi phí marketing của từng kênh, nên chưa thể đánh giá hiệu quả của các kênh bán theo chi phí.

---

## 7. Kết luận

Qua 6 câu hỏi phân tích, có thể rút ra bức tranh chung như sau:

1. **Khách hàng:** chủ yếu là Consumer (54,55%) và tập trung ở South. Độ tuổi và giới tính không tạo ra khác biệt lớn về phân khúc.
2. **Doanh thu dựa vào khách cũ:** 95% khách mua từ 2 lần trở lên và tạo ra gần 99% doanh thu. Doanh thu đi ngang quanh \$29 triệu mỗi năm.
3. **Kênh bán:** Mobile App và Website mang về khoảng 75% doanh thu và gần 70% khách mới.
4. **Sản phẩm:** doanh thu đến từ các nhóm hàng giá trị cao (Electronics, Jewelry, Home Appliances). Bán nhiều chưa chắc đã có doanh thu cao.
5. **Trải nghiệm giao hàng:** khoảng 1/7 đơn bị giao trễ, tình hình không cải thiện trong 5 năm, và đơn trễ bị chấm điểm thấp hơn.
6. **Khách mới:** ít và giảm dần trong năm 2025. Mùa cao điểm cuối năm chủ yếu là khách cũ quay lại.
7. **Lợi nhuận:** Consumer có lợi nhuận mỗi đơn ổn định và hiệu quả chi phí cao nhất, còn Premium và VIP thấp hơn kỳ vọng.

**Đề xuất cho kế hoạch marketing:**

- Duy trì chương trình khách hàng thân thiết để giữ tập khách hiện có. Song song đó, đẩy mạnh thu hút khách mới qua Mobile App và Website, đặc biệt với chương trình giới thiệu bạn bè vào tháng 11–12.
- Tập trung quảng cáo và tồn kho cho các nhóm hàng giá trị cao, đồng thời theo dõi chất lượng của Home Appliances.
- Giảm tỷ lệ giao trễ và có chính sách hỗ trợ khách khi đơn bị trễ.
- Xem lại ưu đãi dành cho Premium và VIP, tiếp tục mở rộng Consumer. Giữ vững thị trường South và thử nghiệm một chiến dịch nhỏ ở North trước khi mở rộng.

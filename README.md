# DỰ ÁN THU THẬP DỮ LIỆU XỔ SỐ MIỀN BẮC (XSMB) QUA API

## 1. Giới thiệu

Dự án được xây dựng nhằm thu thập dữ liệu kết quả xổ số miền Bắc (XSMB) thông qua API của [xosoapi.online](https://xosoapi.online).

Chương trình sử dụng Python để gửi yêu cầu đến API, lấy dữ liệu từ nhiều trang, lưu dữ liệu thô dưới định dạng JSON, lọc dữ liệu theo khu vực miền Bắc, chuyển đổi dữ liệu thành Pandas DataFrame và xuất kết quả ra file CSV.

Dự án được tổ chức thành các module riêng biệt nhằm nâng cao khả năng đọc hiểu, bảo trì và tái sử dụng mã nguồn.

## 2. Chức năng chính

- Gửi yêu cầu đến API để thu thập dữ liệu xổ số.
- Hỗ trợ lấy dữ liệu từ nhiều trang (Pagination).
- Lưu dữ liệu thô vào file JSON.
- Lọc dữ liệu theo khu vực miền Bắc.
- Chuyển đổi dữ liệu thành Pandas DataFrame.
- Xuất dữ liệu đã xử lý sang file CSV.
- Sử dụng module `logging` để theo dõi quá trình thực thi chương trình.
- Hỗ trợ truyền tham số thông qua dòng lệnh (Command-Line Arguments).
- Cho phép tùy chỉnh số trang, số bản ghi và tên file đầu ra.

## 3. Công nghệ sử dụng

| Công nghệ | Mục đích |
|---|---|
| Python | Ngôn ngữ lập trình chính |
| Requests | Gửi HTTP Request và lấy dữ liệu từ API |
| Pandas | Xử lý và chuyển đổi dữ liệu |
| xosoapi.online API | Nguồn cung cấp dữ liệu xổ số |
| Logging | Ghi nhận thông tin trong quá trình thực thi |
| Git & GitHub | Quản lý mã nguồn và lưu trữ dự án |

## 4. Cấu trúc dự án

```text
xsmb_project_logging/
│
├── xsmb/
│   ├── __init__.py
│   ├── api_client.py
│   ├── config.py
│   ├── storage.py
│   └── transform.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

**Mô tả các thành phần:**

| File / Thư mục | Chức năng |
|---|---|
| `xsmb/` | Chứa các module xử lý chính của dự án |
| `__init__.py` | Khai báo thư mục `xsmb` là một Python package |
| `config.py` | Lưu cấu hình API, tên khu vực và thiết lập logging |
| `api_client.py` | Gửi yêu cầu API và thu thập dữ liệu từ nhiều trang |
| `storage.py` | Đọc và ghi dữ liệu JSON |
| `transform.py` | Lọc dữ liệu, chuyển đổi thành DataFrame và xuất CSV |
| `main.py` | Chương trình chính, điều phối toàn bộ quy trình |
| `requirements.txt` | Danh sách các thư viện Python cần cài đặt |
| `README.md` | Tài liệu giới thiệu và hướng dẫn sử dụng dự án |
| `.gitignore` | Khai báo các file và thư mục Git cần bỏ qua |

## 5. Hướng dẫn cài đặt

### Bước 1: Clone repository

Mở Terminal và chạy lệnh:

```bash
git clone https://github.com/lamchamhuy/xsmb_project_logging.git
```

Di chuyển vào thư mục dự án:

```bash
cd xsmb_project_logging
```

### Bước 2: Tạo môi trường ảo

```bash
python -m venv .venv
```

### Bước 3: Kích hoạt môi trường ảo

Đối với Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Bước 4: Cài đặt các thư viện cần thiết

```bash
pip install -r requirements.txt
```

Sau khi cài đặt hoàn tất, môi trường đã sẵn sàng để chạy chương trình.

## 6. Cấu hình API

Dự án sử dụng API của [xosoapi.online](https://xosoapi.online) để thu thập dữ liệu kết quả xổ số.

Trước khi chạy chương trình, cần có API Key hợp lệ.

Mở file:

```text
xsmb/config.py
```

Tìm dòng:

```python
API_KEY = "YOUR_API_KEY_HERE"
```

Thay `YOUR_API_KEY_HERE` bằng API Key hợp lệ của bạn.

**Lưu ý bảo mật:**

- Không chia sẻ API Key cá nhân.
- Không commit API Key thật lên GitHub.
- Không đưa API Key vào README hoặc các file mã nguồn công khai.
- Nếu API Key bị lộ, cần thu hồi hoặc thay thế bằng key mới.

## 7. Hướng dẫn sử dụng

### 7.1. Chạy chương trình với tham số mặc định

```bash
python main.py
```

### 7.2. Tùy chỉnh số trang và số bản ghi

Ví dụ lấy dữ liệu từ 3 trang, mỗi trang 100 bản ghi:

```bash
python main.py --pages 3 --limit 100
```

### 7.3. Tùy chỉnh tên file đầu ra

```bash
python main.py --pages 3 --limit 100 --output-json raw_data.json --output-csv results.csv
```

### 7.4. Thay đổi mức độ ghi log

```bash
python main.py --pages 3 --limit 100 --log-level DEBUG
```

Các mức logging được hỗ trợ:

- `DEBUG`: Hiển thị thông tin chi tiết phục vụ kiểm tra và gỡ lỗi.
- `INFO`: Hiển thị thông tin về quá trình thực thi.
- `WARNING`: Hiển thị các cảnh báo.
- `ERROR`: Hiển thị các lỗi xảy ra.

### 7.5. Xem hướng dẫn các tham số

```bash
python main.py --help
```

## 8. Kết quả đầu ra

Sau khi chương trình chạy thành công, hệ thống tạo ra hai file dữ liệu chính:

| File | Mô tả |
|---|---|
| `full_draws.json` | Lưu dữ liệu thô thu thập được từ API |
| `xsmb_results.csv` | Lưu dữ liệu xổ số miền Bắc sau khi xử lý |

**Cấu trúc dữ liệu CSV:**

| Tên cột | Mô tả |
|---|---|
| `date` | Ngày quay thưởng |
| `KetquaDB` | Kết quả giải Đặc Biệt |
| `KetquaG1` | Kết quả giải Nhất |
| `KetquaG2` | Kết quả giải Nhì |

## 9. Quy trình xử lý dữ liệu

Chương trình thực hiện các bước xử lý theo quy trình sau:

```text
        API Request
             |
             v
   Thu thập dữ liệu từ API
             |
             v
     Lấy dữ liệu nhiều trang
             |
             v
    Lưu dữ liệu thô vào JSON
             |
             v
   Lọc dữ liệu khu vực miền Bắc
             |
             v
  Chuyển đổi dữ liệu thành DataFrame
             |
             v
       Xuất dữ liệu CSV
```

## 10. Logging

Dự án sử dụng module `logging` có sẵn trong Python để ghi nhận và theo dõi quá trình hoạt động của chương trình.

Thay vì sử dụng nhiều câu lệnh `print()`, chương trình sử dụng logging để phân loại thông tin theo các mức độ khác nhau:

- `DEBUG`
- `INFO`
- `WARNING`
- `ERROR`

Việc sử dụng logging giúp theo dõi tiến trình thu thập dữ liệu, kiểm tra số lượng bản ghi, phát hiện các trang API gặp lỗi và hỗ trợ quá trình gỡ lỗi.

## 11. Tác giả

Dự án được thực hiện nhằm thực hành:

- Làm việc với REST API.
- Thu thập dữ liệu bằng Python.
- Xử lý dữ liệu với Pandas.
- Tổ chức chương trình theo mô hình module.
- Sử dụng Logging để quản lý thông tin thực thi.
- Quản lý mã nguồn bằng Git và GitHub.

**GitHub Repository:**

https://github.com/lamchamhuy/xsmb_project_logging

# Learning Python

Dự án tự học lập trình Python, sử dụng **Python 3.12+** và trình quản lý dự án **[uv](https://docs.astral.sh/uv/)**.

## Cấu trúc thư mục

```text
Learning-Python/
├── data/                   # Dữ liệu mẫu dùng cho bài học và bài tập
├── exercises/              # Các bài tập thực hành
├── lessons/                # Các bài học Python
│   └── bai1_hello.py       # Bài 1: In "Hello"
├── src/
│   └── learning_python/    # Mã nguồn package chính của dự án
├── .python-version         # Phiên bản Python mặc định (3.12)
├── pyproject.toml          # Cấu hình dự án và dependencies
└── uv.lock                 # File khóa phiên bản thư viện
```

## Yêu cầu

- **Python** `>= 3.12`
- **uv** (khuyên dùng để quản lý môi trường ảo và thư viện nhanh chóng)

## Cách cài đặt

### 1. Cài đặt `uv` (nếu chưa có)

- **Windows (PowerShell):**
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```
- **macOS / Linux:**
  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

Kiểm tra cài đặt thành công:
```bash
uv --version
```

### 2. Đồng bộ môi trường dự án

Mở terminal tại thư mục gốc của dự án (`Learning-Python`) và chạy:

```bash
uv sync
```

Lệnh này sẽ tự động tải Python 3.12 (nếu máy chưa có), tạo môi trường ảo `.venv` và cài đặt toàn bộ thư viện khai báo trong `pyproject.toml`.

## Cách chạy file

### Cách 1: Dùng `uv run` (Khuyên dùng)

Không cần kích hoạt môi trường ảo thủ công, chạy trực tiếp file Python bất kỳ:

```bash
# Chạy một file bài học
uv run python lessons/bai1_hello.py

# Chạy một file bài tập
uv run python exercises/<ten_file>.py

# Chạy lệnh mặc định của package (src/learning_python)
uv run learning-python
```

### Cách 2: Kích hoạt môi trường ảo `.venv`

1. Kích hoạt môi trường ảo:
   - **Windows (PowerShell):**
     ```powershell
     .\.venv\Scripts\Activate.ps1
     ```
   - **Windows (Command Prompt / CMD):**
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```

2. Chạy file Python:
   ```bash
   python lessons/bai1_hello.py
   ```

3. Khi xong, thoát môi trường ảo bằng lệnh:
   ```bash
   deactivate
   ```

## Một số lệnh `uv` hữu ích

```bash
# Cài thêm thư viện mới (ví dụ: requests, pandas)
uv add requests

# Gỡ bỏ thư viện
uv remove requests
```

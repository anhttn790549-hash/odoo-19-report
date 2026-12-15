# BÁO CÁO CÁ NHÂN

## PHÂN TÍCH CÁC MÔ-ĐUN ODOO VÀ XÁC ĐỊNH NHỮNG THÀNH PHẦN CẦN QUẢN LÝ TRONG KHO LƯU TRỮ GIT

**Họ và tên :** Trần Trọng Nhật Anh

**Mã số sinh viên :** 079207040549

---

## 1. MỤC TIÊU THỰC HIỆN

Tìm hiểu hệ thống Odoo 19 ERP, phân tích cấu trúc các mô-đun và xác định những thành phần cần được quản lý trong kho lưu trữ Git.

Thông qua bài tập, em mong muốn hiểu rõ cách tổ chức mã nguồn, quản lý phiên bản và phối hợp làm việc nhóm trong quá trình phát triển phần mềm.

## 2. NỘI DUNG THỰC HIỆN

### 2.1. Tìm hiểu hệ thống Odoo

- Tìm hiểu tổng quan về Odoo 19 Community và vai trò của hệ thống ERP.
- Tìm hiểu cấu trúc và chức năng của các mô-đun trong Odoo.
- Tìm hiểu các thành phần cơ bản của Custom Module như `__manifest__.py`, `__init__.py`, `models/`, `views/` và `security/`.
- Tìm hiểu cách mở rộng chức năng Odoo thông qua Custom Module.

### 2.2. Phân tích các thành phần cần quản lý bằng Git

Qua quá trình tìm hiểu, em xác định các thành phần quan trọng cần được quản lý trong repository gồm:

- Mã nguồn Python của các Custom Module.
- Các file XML dùng để xây dựng giao diện.
- File cấu hình Docker Compose.
- Các file cấu hình mẫu của hệ thống.
- Tài liệu hướng dẫn và báo cáo dự án.
- Các file kiểm thử chương trình.

Bên cạnh đó, cần loại trừ những file chứa thông tin nhạy cảm như mật khẩu, file `.env`, dữ liệu sao lưu và database dump.

### 2.3. Phân tích cấu trúc Repository trên GitHub

Qua quá trình tìm hiểu repository `odoo_lab` của nhóm, em nhận thấy các thành phần chính gồm:

**a. addons/lab_sale_extension/**

Chứa mã nguồn Custom Module dùng để mở rộng chức năng Sales trong Odoo. Việc lưu trữ module trong thư mục riêng giúp thuận tiện cho việc chỉnh sửa và phát triển thêm chức năng.

**b. config/**

Dùng để lưu trữ các file cấu hình của hệ thống Odoo, giúp quản lý môi trường triển khai rõ ràng hơn.

**c. .env.example**

Là file mẫu chứa các biến môi trường cần thiết để thiết lập hệ thống. File này hỗ trợ các thành viên tạo cấu hình riêng trên máy tính cá nhân.

**d. .gitignore**

Dùng để xác định những file và thư mục không cần đưa lên GitHub, chẳng hạn như file chứa mật khẩu và dữ liệu tạm thời.

**e. README.md**

Cung cấp thông tin tổng quan về dự án, mục tiêu thực hiện, công nghệ sử dụng, cấu trúc thư mục và hướng dẫn cài đặt hệ thống.

**f. compose.yaml**

Chứa cấu hình Docker Compose để quản lý các dịch vụ cần thiết cho hệ thống Odoo, hỗ trợ triển khai môi trường phát triển thuận tiện hơn.

Qua quá trình phân tích, em nhận thấy việc tổ chức các thành phần thành từng thư mục và file riêng biệt giúp repository dễ theo dõi, quản lý và cập nhật.


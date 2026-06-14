import os

def create_logs_dir_name(file_name):
    """hàm kiểm tra xem thư mục này đã tồn tại chưa
    Nếu chưa tồn tại thì tạo mới thư mục đó.
    os.path.exists :kiemr tra xem thư mục có tồn tại ko
    os.makedirs tạo thư mục
    Args:
        file_name (String): Tên thư mục mới cần tạo
    """
    if not os.path.exists(file_name):
        os.makedirs(file_name)
        print(f"Đã tạo thư mục{file_name}")










   
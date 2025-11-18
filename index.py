"""
Dự án triển khai với mục tiêu dùng AI extract các website thuộc dạng public,
và trích xuất thông tin theo cấu trúc đã thiết lập mà không cần phải thiết lập bằng tay từng thuộc tính trừ các tình huống đặc biệt.

Version: 0.1 (Beta)
Author: Nguyễn Khải Nam
Create Date: 16/11/2025 (DD-MM-YYYY)

Dữ liệu sẽ được lưu vào MongoDB
Cấu trúc đã được thiết lập từ trước (đây là cấu trúc chung mà author đặt ra)
Dự án sẽ chạy crawl theo thời gian thực hoặc nếu cần tự chỉ định thiết lập.
"""

# Hàm chạy chính
def main():
    # Các url sẽ thực hiện crawl
    '''
        Truyền vào trong url object thế này
        {
            "page": name,
            "urls": []
        }
    '''
    urls = [
        {
            "page": 'mitsui',
            "urls": ["https://www.mitsui-chintai.co.jp/rf/tatemono/408/401"]
        },
        {
            "page": 'tokyu',
            "urls": ["https://rent.tokyu-housing-lease.co.jp/rent/8034677/111841"]
        }
    ]

    


if __name__ == "__main__":
    main()
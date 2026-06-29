# 1. Input:
#   - Danh sách các sách hiện có trong hệ thống, mỗi sách là 1 dictionary chứa: id, title, quantity
# 
# 2. Output:
#   - Một object dạng JSON chứa message (chuỗi thông báo phù hợp) và data (một mảng/danh sách chứa
#    các object sách thỏa mãn điều kiện lọc).
# 
# 3. Điều kiện sắp hết hàng:
#   - Giá trị thuộc tính quantity nằm trong khoảng: 0 <= quantity <= 5
# 
# 4. Đề xuất giải pháp
#   - Cách 1: Dùng vòng lặp for truyền thống
#   - Cách 2: Sử dụng List comprehension kết hợp hàm lọc bổ trợ
# 5. Bảng so sánh
# | Tiêu chí             | Vòng lặp for                         | List comprehension                  |
# |----------------------|--------------------------------------|-------------------------------------|
# | Độ dễ hiểu           | Cao (Tuần tự, rõ ràng)               | Trung bình (Gộp nhiều logic 1 dòng) |
# | Độ ngắn gọn          | Thấp (Tốn nhiều dòng thụt lề)        | Cao (Tối giản số dòng code)         |
# | Dễ xử lý bẫy dữ liệu | Rất cao (Dễ chèn if loại trừ dữ liệu)| Thấp (Dễ rối mắt khi check lỗi)     |
# | Dễ bảo trì           | Cao (Dễ chỉnh sửa nghiệp vụ kho)     | Trung bình (Khó debug từng bước)    |
#
# --> Lựa chọn cách 1: Dùng vòng lặp for
# Lý do chọn: Bài toán có nhiều bẫy dữ liệu phức tạp (thiếu trường, số lượng âm). Việc sử dụng 
#    vòng lặp for giúp viết mã tường minh, bóc tách các điều kiện kiểm tra dữ liệu lỗi một cách 
#    rõ ràng nhất, giúp hệ thống hoạt động ổn định và dễ bảo trì.

# Code hoàn chỉnh 
from fastapi import FastAPI

app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock_books = []

    for book in books:
        if "quantity" not in book:
            continue

        if book["quantity"] < 0:
            continue

        if book["quantity"] <= 5:
            low_stock_books.append(book)

    if not low_stock_books:
        return{
            "message":"Không có sách nào sắp hết hàng",
            "data": []
        }

    return{
        "message":"Danh sách sách sắp hết hàng",
        "data": low_stock_books
    }
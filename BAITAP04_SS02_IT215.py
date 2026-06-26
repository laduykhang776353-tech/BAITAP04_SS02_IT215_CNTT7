# Source code hoàn chỉnh

from fastapi import FastAPI

app = FastAPI(
    title="API lấy danh sách sắp hết hàng"
)

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]

@app.get ("/books/low_stock")
def get_books_low_stock ():
    books_low_stock = []
    for book in books:
        quantity = book.get("quantity")

        if quantity is None:
            continue

        if quantity < 0:
            continue

        if quantity <= 5:
            books_low_stock.append(book)

    if not books_low_stock:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": books_low_stock
    }

    
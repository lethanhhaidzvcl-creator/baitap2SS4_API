# ============================
# Họ và tên : Lê Thanh Hải
# Mã sinh viên: N25DTCN015
# Bài tập: [Vận dụng cơ bản 2] Sai sót trong API lọc đơn hàng theo trạng thái
# ============================

from fastapi import FastAPI

app = FastAPI()

# Dữ liệu giả lập
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]

@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    valid_status = ["pending", "paid", "cancelled"]

    # Kiểm tra trạng thái hợp lệ
    if status not in valid_status:
        return {
            "message": "Trạng thái đơn hàng không hợp lệ"
        }

    # Lọc đơn hàng theo trạng thái
    result = []

    for order in orders:
        if order["status"] == status:
            result.append(order)

    return result
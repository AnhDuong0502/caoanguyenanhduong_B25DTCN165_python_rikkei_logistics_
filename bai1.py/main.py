from tabulate import tabulate
from datetime import datetime

from utils.file_helper import create_logs_dir_name 
from core.geo_calculator import calculate_distance
from core.time_estimator import predict_eta


shipments = [
    {
        "id": "TRK-001",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 10.8231,
        "to_lon": 106.6297,
        "depart": "2026-06-10 08:00:00",
        "deadline": "2026-06-11 12:00:00",
    },
    {
        "id": "TRK-002",
        "from_lat": 21.0285,
        "from_lon": 105.8542,
        "to_lat": 16.0544,
        "to_lon": 108.2022,
        "depart": "2026-06-10 09:30:00",
        "deadline": "2026-06-10 15:00:00",
    },
]

print("====== HỆ THỐNG ĐIỀU PHỐI RIKKEI LOGISTICS =======")

create_logs_dir_name("logs")
print("[INFO] Khởi tạo hệ thống lưu trữ log hành trình... Thành công.")

table_data = []

for shipment in shipments:
    distance = calculate_distance(
        shipment["from_lat"],
        shipment["from_lon"],
        shipment["to_lat"],
        shipment["to_lon"],
    )

    eta = predict_eta(
        shipment["depart"],
        distance,
    )

    deadline = datetime.strptime(
        shipment["deadline"],
        "%Y-%m-%d %H:%M:%S",
    )

    status = (
        " CẢNH BÁO"
        if eta > deadline
        else " AN TOÀN"
    )

    table_data.append([
        shipment["id"],
        f"{distance:.2f} km",
        shipment["depart"],
        eta.strftime("%Y-%m-%d %H:%M:%S"),
        status,
    ])



print()
print(tabulate(
    table_data,
    headers =["Mã xe","Khoảng cách","Khởi hành", "ETA", "Trạng thái"],
    tablefmt="fancy_grid",
   
))

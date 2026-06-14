from datetime import datetime, timedelta


def predict_eta(departure_str, distance_km, speed=60):
    """Hàm trả về thời gian tới nơi dự kiến
    strptime() là hàm Chuyển chuỗi (string) thành đối tượng datetime.
    timedelta() là 1 hàm dùng để biểu diễn tg vd truyền vào 2 thì nó sẽ hiểu là 2:00:00
    Args:
        departure_str (_type_): _description_
        distance_km (_type_): _description_
        speed (int, optional): _description_. Defaults to 60.

    Returns:
        _type_: _description_
    """
    departure_time = datetime.strptime(
        departure_str,
        "%Y-%m-%d %H:%M:%S"
    )

    travel_time = distance_km / speed

    eta = departure_time + timedelta(hours=travel_time)

    return eta
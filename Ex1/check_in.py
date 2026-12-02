"""Nghiệp vụ danh sách hành khách check-in chuyến VJ123 của Vietjet Air."""

import re

SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20


def make_passengers():
    """Có sẵn. Trả về bản sao danh sách mẫu (đã xếp tăng dần theo mã)."""
    return [p[:] for p in SAMPLE_PASSENGERS]


def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"


def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số."""
    code = text.strip().upper()
    if re.fullmatch(r"[A-Z]{2}\d{3}", code) is None:
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return code


def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError."""
    try:
        count = int(text.strip())
    except (TypeError, ValueError):
        raise ValueError("Số hành khách phải là số nguyên dương")
    if count <= 0 or text.strip() != str(count):
        raise ValueError("Số hành khách phải là số nguyên dương")
    return count


def first_k(passengers, k):
    """List k hành khách đầu (ít hơn k thì trả tất cả); không làm đổi passengers."""
    return [p[:] for p in passengers[:k]]


def last_k(passengers, k):
    """List k hành khách cuối, giữ thứ tự (ít hơn k thì trả tất cả); không làm đổi passengers."""
    return [p[:] for p in (passengers[-k:] if k < len(passengers) else passengers)]


def find_linear(passengers, code):
    """Tìm tuần tự từ đầu tới cuối. Trả về (hành khách hoặc None, số lần so sánh mã)."""
    for comparisons, passenger in enumerate(passengers, 1):
        if passenger[0] == code:
            return passenger, comparisons
    return None, len(passengers)


def find_early_stop(passengers, code):
    """Tìm từ đầu và dừng khi gặp mã lớn hơn code."""
    for comparisons, passenger in enumerate(passengers, 1):
        if passenger[0] == code:
            return passenger, comparisons
        if passenger[0] > code:
            return None, comparisons
    return None, len(passengers)


def check_in(passengers, code_text, name, kg_text):
    """Thêm hành khách vào đúng vị trí; trả về vị trí đếm từ 1."""
    code = normalize_code(code_text)
    if any(passenger[0] == code for passenger in passengers):
        raise ValueError(f"Mã đặt chỗ {code} đã check-in")
    if not name.strip():
        raise ValueError("Họ tên không được để trống")
    try:
        kg = int(kg_text.strip())
    except (TypeError, ValueError):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    if kg < 0 or kg > 40 or kg_text.strip() != str(kg):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")

    position = 0
    while position < len(passengers) and passengers[position][0] < code:
        position += 1
    passengers.insert(position, [code, name.strip(), kg])
    return position + 1


def baggage_stats(passengers):
    """Trả về tổng kg và số người vượt BAGGAGE_LIMIT, không tạo list phụ."""
    total_kg = 0
    over_limit = 0
    for passenger in passengers:
        total_kg += passenger[2]
        if passenger[2] > BAGGAGE_LIMIT:
            over_limit += 1
    return total_kg, over_limit

"""Chương trình menu dòng lệnh quầy check-in Vietjet."""

from check_in import (make_passengers, format_passenger, normalize_code, parse_count,
                      first_k, last_k, find_linear, find_early_stop, check_in,
                      baggage_stats)


def show_menu():
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    for index, passenger in enumerate(passengers, 1):
        print(f"{index}. {format_passenger(passenger)}")


def view_menu(passengers):
    print("1. Toàn bộ  2. k người đầu  3. k người cuối")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        selected = passengers
    elif choice in ("2", "3"):
        try:
            k = parse_count(input("Số hành khách: "))
        except ValueError as error:
            print(f"Lỗi: {error}")
            return
        selected = first_k(passengers, k) if choice == "2" else last_k(passengers, k)
    else:
        print("Lựa chọn không hợp lệ.")
        return
    print_list(selected)
    if choice == "1":
        print(f"Tổng: {len(passengers)} hành khách")


def checkin_menu(passengers):
    code = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg = input("Hành lý ký gửi (kg): ")
    try:
        position = check_in(passengers, code, name, kg)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    print(f"Đã check-in {passengers[position - 1][0]} ở vị trí {position}/{len(passengers)}.")


def find_menu(passengers):
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")
    choice = input("Chọn cách tìm: ").strip()
    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return
    try:
        code = normalize_code(input("Mã đặt chỗ: "))
    except ValueError as error:
        print(f"Lỗi: {error}")
        return
    finder = find_linear if choice == "1" else find_early_stop
    passenger, comparisons = finder(passengers, code)
    label = "Tìm tuần tự" if choice == "1" else "Tìm có dừng sớm"
    result = format_passenger(passenger) if passenger else f"không có {code}"
    print(f"{label}: {result} (so sánh {comparisons} mã).")


def main():
    passengers = make_passengers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(passengers)
        elif choice == "2":
            checkin_menu(passengers)
        elif choice == "3":
            find_menu(passengers)
        elif choice == "4":
            total_kg, over_limit = baggage_stats(passengers)
            print(f"Tổng hành lý: {total_kg} kg. Vượt 20 kg: {over_limit} hành khách.")
        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()

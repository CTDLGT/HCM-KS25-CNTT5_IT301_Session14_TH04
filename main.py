"""Chương trình menu dòng lệnh quét vé Lotte Cinema. Chạy: python main.py"""
from quet_ve import make_show, scan, refund, arrived_line, not_arrived


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LOTTE CINEMA - SOÁT VÉ =====")
    print("1. Quét vé")
    print("2. Hoàn vé")
    print("3. Thống kê suất chiếu")
    print("4. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-4; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tickets, scanned = make_show(), set()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-4): ").strip()
            if choice == "4":
                print(f"{arrived_line(tickets, scanned)}. Đóng cửa phòng chiếu!")
                break
            if choice == "1":
                code = input("Mã vé: ")
                seat = scan(tickets, scanned, code)
                print(f"Mời vào, ghế {seat}.")
            elif choice == "2":
                code = input("Mã vé: ")
                seat = refund(tickets, scanned, code)
                print(f"Đã hoàn vé, ghế {seat} được mở bán lại.")
            elif choice == "3":
                print("1. Số khách đã vào")
                print("2. Vé chưa vào")
                option = input("Chọn thống kê (1-2): ").strip()
                if option == "1":
                    print(arrived_line(tickets, scanned))
                elif option == "2":
                    pending = not_arrived(tickets, scanned)
                    print("Chưa vào: " + ", ".join(pending) if pending else "không có")
                else:
                    print("Lựa chọn không hợp lệ.")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()

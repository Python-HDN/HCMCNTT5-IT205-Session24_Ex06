class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available


def find_drink_by_code(menu, code):
    code = code.strip().upper()

    for drink in menu:
        if drink.code == code:
            return drink

    return None


def show_drinks(menu):
    print("\n--- DANH SÁCH ĐỒ UỐNG ---\n")

    if len(menu) == 0:
        print("Danh sách đồ uống đang trống!")
        return

    print(f"{'Mã món':<8} | {'Tên món':<20} | {'Giá bán':>10} | {'Trạng thái':<12}")
    print("-" * 60)

    for drink in menu:
        if drink.is_available:
            status = "Đang bán"
        else:
            status = "Ngừng bán"

        print(
            f"{drink.code:<8} | "
            f"{drink.name:<20} | "
            f"{drink.price:>10,} | "
            f"{status:<12}"
        )


def add_new_drink(menu):
    print("\n--- THÊM ĐỒ UỐNG MỚI ---")

    code = input("Nhập mã món: ").strip().upper()

    if not code:
        print("Mã món không được để trống!")
        return

    existed_drink = find_drink_by_code(menu, code)

    if existed_drink is not None:
        print("Mã món đã tồn tại trong hệ thống!")
        return

    name = input("Nhập tên món: ").strip().title()

    if not name:
        print("Tên món không được để trống!")
        return

    try:
        price = int(input("Nhập giá bán: "))

        if price <= 0:
            print("Giá bán không hợp lệ!")
            return

    except ValueError:
        print("Giá bán không hợp lệ!")
        return

    new_drink = Drink(code, name, price)
    menu.append(new_drink)

    print(f"Thành công: Đã thêm món {new_drink.name} vào thực đơn!")


def update_drink_status(menu):
    print("\n--- CẬP NHẬT TRẠNG THÁI KINH DOANH ---")

    code = input("Nhập mã món cần cập nhật: ").strip().upper()

    drink = find_drink_by_code(menu, code)

    if drink is None:
        print("Không tìm thấy món có mã này!")
        return

    drink.toggle_available()

    if drink.is_available:
        status = "Đang bán"
    else:
        status = "Ngừng bán"

    print(f"Đã cập nhật trạng thái món {drink.code}.")
    print(f"Trạng thái hiện tại: {status}")


def main():
    menu = [
        Drink("CF01", "Cà phê sữa", 35000),
        Drink("TS01", "Trà sữa matcha", 45000),
        Drink("TD01", "Trà đào cam sả", 40000)
    ]

    while True:
        try:
            choice = int(input("""
=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
Chọn chức năng (1-4): """))

            match choice:
                case 1:
                    show_drinks(menu)

                case 2:
                    add_new_drink(menu)

                case 3:
                    update_drink_status(menu)

                case 4:
                    print(
                        "Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                    break

                case _:
                    print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4!")

        except ValueError:
            print("Lựa chọn không hợp lệ. Vui lòng nhập số!")


if __name__ == "__main__":
    main()

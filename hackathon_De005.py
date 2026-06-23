from tabulate import tabulate
class Booking:
    def __init__(self, id, customer_name, room_number, room_price, nights, service_fee, discount):
        self.id = id
        self.customer_name = customer_name
        self.room_number = room_number
        self.room_price = room_price
        self.nights = nights
        self.service_fee = service_fee
        self.discount = discount
        self.total_rent = 0
        self.rent_type = ""
    
    def calculate_total_rent(self):
        total_price = self.room_price * self.nights + self.service_fee - self.discount
        self.total_rent = 0 if total_price < 0 else total_price
    
    def classify_rent(self):
        total = self.total_rent
        if total >= 7_000_000:
            self.rent_type = "VIP"
        elif total >= 3_000_000:
            self.rent_type = "Cao cấp"
        elif total >= 1_000_000:
            self.rent_type = "Tiêu chuẩn"
        else:
            self.rent_type = "Tiết kiệm"
    
class BookingManager:
    def __init__(self):
        self.bookings = []
    
    def if_the_id_in_the_list (self, id_to_find):
        return any (book.id == id_to_find for book in self.bookings)
    def find_the_book_in_the_list(self, id_to_do):
        return next((book for book in self.bookings if book.id == id_to_do))
        
    
    def add_booking(self):
        print(">>>>>>>>>>>>>>>>>> ĐẶT THÊM PHÒNG MỚI <<<<<<<<<<<<<<<<<<<<")
        while True:
            room_code = input("Vui lòng nhập mã phòng: ").strip().upper()
            if not room_code:
                print("Lỗi ! Mã phòng không được để trống !")
                continue 
            if self.if_the_id_in_the_list(room_code):
                print("Lỗi ! Đã có mã trùng trong danh sách ")
                continue 
            break 
        while True:
            customer_name = input("Vui lòng nhập tên khách hàng: ").strip().title()
            if not customer_name:
                print("Lỗi ! Tên khách hàng không được để trống !")
                continue 
            break 
        while True:
            room_number = input("Vui lòng nhập số phòng: ").strip()
            if not room_number:
                print("Số phòng không được rỗng !")
                continue 
            break 
        while True:
            try:
                room_cost = float(input("Vui lòng nhập giá phòng trong 1 đêm: "))
                if room_cost < 0 :
                    print("Giá phòng một đêm phải lớn hơn hoặc bằng 0")
                    continue 
            except ValueError:
                print("Giá trị không hợp lệ !")
                continue
            break 
        while True:
            try:
                nights = int(input("Vui lòng nhập số đêm thuê: "))
                if nights < 1 or nights > 365:
                    print("Lỗi ! Số đêm thuê phải là số nguyên từ 1 đến 365")
                    continue 
            except:
                print("Lỗi Số đêm không hợp lệ !")
                continue 
            break 
        while True:
            try:
                service_fee = float(input("Vui lòng nhập phụ phí: "))
                if service_fee < 0:
                    print("Phụ phí dịch vụ phải lớn hơn hoặc bằng 0")
                    continue 
            except ValueError:
                print("Phụ phí không phù hợp với dữ liệu !")
                continue 
            break 
        while True:
            try:
                disscount = float(input("Vui lòng nhập giảm giá: "))
                if disscount < 0:
                    print("giảm giá dịch vụ phải lớn hơn hoặc bằng 0")
                    continue 
            except ValueError:
                print("giảm giá không phù hợp với dữ liệu !")
                continue 
            break 
        self.bookings.append(Booking(room_code, customer_name, room_number, room_cost, nights, service_fee, disscount))
        update_book = self.bookings[-1]
        update_book.calculate_total_rent()
        update_book.classify_rent()
        print(f"Đặt phòng {room_code} Thành công ! quý khách có thể xem ở chức năng 1")
    def show_all(self):
        if not self.bookings:
            print("Danh sách đang còn trống !")
            return 
        data = [
            [
                book.id,
                book.customer_name,
                book.room_number,
                self.format_the_money(book.room_price),
                book.nights,
                self.format_the_money(book.service_fee),
                self.format_the_money(book.discount),
                self.format_the_money(book.total_rent),
                book.rent_type,
            ]
            for book in self.bookings
        ]
        header = ["MÃ PHÒNG", "KHÁCH HÀNG", "SỐ PHÒNG", "GIÁ PHÒNG", "SỐ ĐÊM THUÊ", "PHỤ PHÍ", "GIẢM GIÁ", "TỔNG TIỀN THUẾ", "PHÂN LOẠI"]
        print(tabulate(data, headers=header, tablefmt="fancy_grid"))
    def update_booking(self):
        print(">>>>>>>>>>>> CẬP NHẬT PHÒNG <<<<<<<<<<<<")
        while True:
            room_code = input("Vui lòng nhập mã phòng cần được cập nhật: ").strip().upper()
            if not room_code:
                print("Lỗi ! Mã phòng không được để trống !")
                continue 
            if not self.if_the_id_in_the_list(room_code):
                print(f"Lỗi ! mã {room_code} Không có trong danh sách ")
                continue 
            break 
        the_book_update = self.find_the_book_in_the_list(room_code)
        print(">>>>>>>>>>>>>>>>>> ĐÃ TÌM THẤY <<<<<<<<<<<<<<<<<")
        print()
        print(f"Thông tin cũ của phòng {room_code}: ")
        print("================================================")
        print(f"Tên Khách hàng: {the_book_update.customer_name}")
        print(f"Phòng số: {the_book_update.room_number}")
        print(f"Số đêm: {the_book_update.nights}")
        print(f"Phụ phí: {the_book_update.service_fee}")
        print(f"Giảm giá: {the_book_update.discount}")
        print("================================================")
        print()
        while True:
            try:
                new_room_cost = float(input("Vui lòng nhập giá phòng trong 1 đêm MỚI: "))
                if new_room_cost < 0 :
                    print("Giá phòng một đêm phải lớn hơn hoặc bằng 0")
                    continue 
            except ValueError:
                print("Giá trị không hợp lệ !")
                continue
            break 
        while True:
            try:
                new_nights = int(input("Vui lòng nhập số đêm thuê MỚI: "))
                if new_nights < 1 or new_nights > 365:
                    print("Lỗi ! Số đêm thuê phải là số nguyên từ 1 đến 365")
                    continue 
            except:
                print("Lỗi Số đêm không hợp lệ !")
                continue 
            break 
        while True:
            try:
                new_service_fee = float(input("Vui lòng nhập phụ phí MỚI: "))
                if new_service_fee < 0:
                    print("Phụ phí dịch vụ phải lớn hơn hoặc bằng 0")
                    continue 
            except ValueError:
                print("Phụ phí không phù hợp với dữ liệu !")
                continue 
            break 
        while True:
            try:
                new_disscount = float(input("Vui lòng nhập giảm giá: "))
                if new_disscount < 0:
                    print("giảm giá dịch vụ phải lớn hơn hoặc bằng 0")
                    continue 
            except ValueError:
                print("giảm giá không phù hợp với dữ liệu !")
                continue 
            break
        the_book_update.room_price = new_room_cost
        the_book_update.nights = new_nights
        the_book_update.service_fee = new_service_fee
        the_book_update.discount = new_disscount
        the_book_update.calculate_total_rent()
        the_book_update.classify_rent()
        print(f"Đã CẬP NHẬT mã phòng {the_book_update.id} thành công !")
    def delete_booking(self):
        print(">>>>>>>>>>>>>>>> XÓA PHÒNG <<<<<<<<<<<<<<<<")
        while True:
            room_code_to_delete = input("Vui lòng nhập mã phòng cần được xóa: ").strip().upper()
            if not room_code_to_delete:
                print("Lỗi ! Mã phòng không được để trống !")
                continue 
            if not self.if_the_id_in_the_list(room_code_to_delete):
                print(f"Lỗi ! mã {room_code_to_delete} Không có trong danh sách ")
                continue 
            break 
        the_book_delete = self.find_the_book_in_the_list(room_code_to_delete)
        while True:
            are_you_sure = input("Bạn có chắc muốn xóa đặt phòng này không? (Y/N): ").strip().upper()
            if not are_you_sure:
                print("Lỗi ! Lựa chọn không được để rỗng !")
                continue 
            if are_you_sure not in ["Y", "N"]:
                print("Lỗi lựa chọn của bạn không hợp lệ ! chỉ được chọn Y/N !")
                continue 
            break 
        if are_you_sure == "Y":
            self.bookings.remove(the_book_delete)
            print("Xóa đặt phòng thành công !")
        else:
            print("Đã hủy thao tác xóa !")
    def search_booking(self):
        if not self.bookings:
            print("chưa có đặt phòng trong danh sách !")
            return
        while True:
            try:
                match int(input(self.show_the_search_menu())):
                    case 1:
                        print()
                        print("==== TÌM KIẾM THEO TÊN KHÁCH HÀNG ====")
                        while True:
                            the_cutomer_name = input("Vui lòng nhập tên khách hàng cần tìm: ").strip()
                            if not the_cutomer_name:
                                print("Tên khách hàng không được để trống !")
                                continue 
                            break 
                        search_data = [book for book in self.bookings if the_cutomer_name.lower() in book.customer_name.lower() ]
                        result, header = self.return_the_data_to_searh(search_data)
                        print("Danh sách tìm kiếm")
                        print(tabulate(result, headers=header, tablefmt="fancy_grid"))
                        print()
                    case 2:
                        print()
                        print("==== TÌM KIẾM THEO MÃ PHÒNG ====")
                        while True:
                            the_room_name = input("Vui lòng nhập số phòng cần tìm: ").strip()
                            if not the_room_name:
                                print("số phòng không được để trống !")
                                continue 
                            break 
                        search_data = [book for book in self.bookings if the_room_name.lower() in book.room_number.lower() ]
                        result, header = self.return_the_data_to_searh(search_data)
                        print("Danh sách tìm kiếm")
                        print(tabulate(result, headers=header, tablefmt="fancy_grid"))
                        print()
                    case 3:
                        print()
                        print("Đang thoát ra khỏi chức năng tìm kiếm....")
                        print()
                        break 
                    case _:
                        print("Lỗi ! Lựa chọn nằm ngoài phạm vi")
            except ValueError:
                print("Lỗi Chức năng chọn phải là số !")
    @staticmethod
    def return_the_data_to_searh(the_list_with_object):
        the_data = [
            [
                book.id,
                book.customer_name,
                book.room_number,
                BookingManager.format_the_money(book.room_price),
                book.nights,
                BookingManager.format_the_money(book.service_fee),
                BookingManager.format_the_money(book.discount),
                BookingManager.format_the_money(book.total_rent),
                book.rent_type,
            ]
            for book in the_list_with_object
        ]
        header = ["MÃ PHÒNG", "KHÁCH HÀNG", "SỐ PHÒNG", "GIÁ PHÒNG", "SỐ ĐÊM THUÊ", "PHỤ PHÍ", "GIẢM GIÁ", "TỔNG TIỀN THUẾ", "PHÂN LOẠI"]
        
        return the_data, header
    @staticmethod 
    def format_the_money(input_money):
        return f"{input_money:,}".replace(",", ".")
    @staticmethod
    def show_the_search_menu() -> str:
        return """================ MENU TÌM KIẾM================
1. Tìm kiếm theo tên khách hàng
2. tìm kiếm theo số phòng
3. Thoát
=====================================
Nhập lựa chọn của bạn: """
    

def show_menu() -> str:
    return """================ MENU ================
1. Hiển thị danh sách đặt phòng
2. Thêm đặt phòng mới
3. Cập nhật đặt phòng
4. Xóa đặt phòng
5. Tìm kiếm đặt phòng
6. Thoát
=====================================
Nhập lựa chọn của bạn: """

def main() -> None:
    books = BookingManager()
    while True:
        try:
            match int(input(show_menu())):
                case 1:
                    print()
                    books.show_all()
                    print()
                case 2:
                    print()
                    books.add_booking()
                    print()
                case 3:
                    print()
                    books.update_booking()
                    print()
                case 4:
                    print()
                    books.delete_booking()
                    print()
                case 5:
                    print()
                    books.search_booking()
                    print()
                case 6:
                    print()
                    print("Cảm ơn bạn đã sử dụng hệ thống quản lý đặt phòng khách sạn!")
                    print()
                    break 
                case _:
                    print()
                    print("Lỗi ! Lựa chọn nằm ngoài phạm vi")
                    print()
        except ValueError:
            print("Lỗi Chức năng chọn phải là số !")

if __name__ == "__main__":
    main()
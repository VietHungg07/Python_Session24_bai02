
class MemberCard:
    def __init__(self, customer_name, points=0):
        self.customer_name = customer_name
        self.__points = 0  # Private Attribute
        # Kiểm tra dữ liệu ban đầu
        if isinstance(points, int) and points >= 0:
            self.__points = points
        else:
            print("Dữ liệu điểm ban đầu không hợp lệ!")
    # Getter
    @property
    def points(self):
        return self.__points
    # Setter
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")
    # Cộng điểm
    def add_points(self, amount):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
            print(f"Đã cộng {amount} điểm.")
        else:
            print("Số điểm cộng không hợp lệ!")
    # Trừ điểm
    def deduct_points(self, amount):
        if not isinstance(amount, int) or amount <= 0:
            print("Số điểm trừ không hợp lệ!")
        elif amount > self.__points:
            print("Không đủ điểm để trừ!")
        else:
            self.__points -= amount
            print(f"Đã trừ {amount} điểm.")
    # Hiển thị thông tin thành viên
    def display_info(self):
        print( "=" * 40)
        print("THÔNG TIN THẺ THÀNH VIÊN")
        print("=" * 40)
        print(f"Tên khách hàng: {self.customer_name}")
        print(f"Điểm tích lũy: {self.__points}")
        print("=" * 40)
    # Static Method kiểm tra Voucher
    @staticmethod
    def is_eligible_for_voucher(bill_amount):
        return bill_amount >= 200000
print("=== KHỞI TẠO THẺ THÀNH VIÊN ===")
card1 = MemberCard("Le Van C", 100)
card1.display_info()
print("=== KIỂM TRA DATA VALIDATION ===")
print("Thử gán điểm âm:")
card1.points = -50
print("Thử gán điểm bằng chuỗi:")
card1.points = "một trăm"
print("Thử gán điểm hợp lệ:")
card1.points = 200
print(f"Điểm hiện tại: {card1.points}")
print("=== KIỂM TRA CỘNG ĐIỂM ===")
card1.add_points(50)
print(f"Điểm hiện tại: {card1.points}")
card1.add_points(-10)
print("=== KIỂM TRA TRỪ ĐIỂM ===")
card1.deduct_points(100)
print(f"Điểm hiện tại: {card1.points}")
card1.deduct_points(500)
print("=== KIỂM TRA VOUCHER ===")
bill1 = 150000
bill2 = 250000 
print(
    f"Hóa đơn {bill1:,} VNĐ có đủ điều kiện nhận Voucher không?"
)
print(MemberCard.is_eligible_for_voucher(bill1))

print(
    f"Hóa đơn {bill2:,} VNĐ có đủ điều kiện nhận Voucher không?"
)
print(MemberCard.is_eligible_for_voucher(bill2))

print("=== THÔNG TIN CUỐI CÙNG ===")
card1.display_info()

print("=== KIỂM TRA ĐÓNG GÓI DỮ LIỆU ===")
try:
    print(card1.__points)
except AttributeError:
    print(
        "Không thể truy cập trực tiếp thuộc tính private __points!"
    )

print(f"Điểm được truy cập qua Property: {card1.points}")
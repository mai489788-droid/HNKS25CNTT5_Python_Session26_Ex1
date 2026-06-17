# # Lớp cha: Nhân vật cơ bản
# class Character:
#     def __init__(self, name, hp, attack_power):
#         self.name = name
#         self.hp = hp
#         self.attack_power = attack_power

# # Lớp con: Chiến binh cận chiến
# class Warrior(Character):
#     def __init__(self, name, hp, attack_power, bonus_armor):
#         # Lỗi 1: Bỏ quên hàm super()
#         self.bonus_armor = bonus_armor

#     def get_total_power(self):
#         return self.attack_power + self.bonus_armor

# # --- KỊCH BẢN MATCHMAKING LỖI ---
# # Tạo 2 đối tượng chiến binh
# w1 = Warrior("Arthur", 1000, 150, 50)  # Sức mạnh tổng: 200
# w2 = Warrior("Lancelot", 900, 180, 10) # Sức mạnh tổng: 190

# # In thông báo xuất trận
# print(f"Chiến binh {w1.name} xuất trận!")

# # So sánh sức mạnh bằng toán tử >
# if w1 > w2:
#     print(f"{w1.name} mạnh hơn {w2.name}!")
# else:
#     print(f"{w2.name} mạnh hơn hoặc hòa!")


# Dòng print(f"Chiến binh {w1.name}...") bị lỗi AttributeError vì lớp Warrior không gọi
# super().__init__(), nên các thuộc tính name, hp, attack_power của lớp Character không được khởi tạo.

# Nếu không dùng super().__init__(), có thể gọi trực tiếp hàm khởi tạo của lớp cha bằng tên lớp 
# (Character.__init__()), nhưng cách này không được khuyến khích vì kém linh hoạt và không phù hợp với đa kế thừa.

# Sau khi sửa lỗi kế thừa, chương trình sẽ báo lỗi TypeError khi dùng toán tử > vì Python không 
# biết cách so sánh hai đối tượng Warrior nếu chưa định nghĩa tiêu chí so sánh.

# Cần khai báo Magic Method __gt__(self, other) để nạp chồng toán tử >. Phương thức này nhận 2 tham 
# số là self và other, dùng để so sánh hai đối tượng dựa trên tổng sức mạnh.


class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()


w1 = Warrior("Arthur", 1000, 150, 50)
w2 = Warrior("Lancelot", 900, 180, 10)
print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")
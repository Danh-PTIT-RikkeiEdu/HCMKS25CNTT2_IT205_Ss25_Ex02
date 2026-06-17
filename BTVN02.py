class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, new_password):
        if len(new_password) >= 6:
            self.__password = new_password
        else:
            print("Password is too short")

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        if "@" in email and "." in email:
            return True
        return False

    @classmethod
    def update_max_profiles(cls, new_limit):
        if new_limit > 0:
            cls.max_profiles = new_limit
            print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {cls.max_profiles}")
        else:
            print("Giới hạn Profile phải lớn hơn 0.")

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
        else:
            self.profiles.append(profile_name)
            print(f"Đã thêm người xem: {profile_name}")

    def upgrade_plan(self, new_plan):
        if new_plan == "Basic" or new_plan == "Standard" or new_plan == "Premium":
            self.__plan = new_plan
            print(f"Nâng cấp gói cước thành công. Gói hiện tại: {self.__plan}")
        else:
            print("Gói cước không hợp lệ. Chỉ chấp nhận Basic, Standard, Premium.")

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Nền tảng: {self.platform_name}")
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")
        
        if len(self.profiles) == 0:
            print("Người xem: Chưa có")
        else:
            profiles_str = ", ".join(self.profiles)
            print(f"Người xem: {profiles_str}")


def main():
    current_account = None

    while True:
        choice = input("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
Chọn chức năng (1-6): """).strip()

        match choice:
            case "1":
                print("\n--- ĐĂNG KÝ TÀI KHOẢN MỚI ---")
                email_input = input("Nhập Email: ").strip()
                
                if not NetflixAccount.validate_email(email_input):
                    print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                else:
                    password_input = input("Nhập Mật khẩu: ").strip()
                    
                    if len(password_input) < 6:
                        print("Password is too short")
                    else:
                        current_account = NetflixAccount(email_input)
                        current_account.password = password_input
                        print("Đăng ký tài khoản thành công!")

            case "2":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    current_account.display_info()

            case "3":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    print("\n--- THÊM NGƯỜI XEM ---")
                    profile_name_input = input("Nhập tên Profile mới: ").strip()
                    
                    if profile_name_input == "":
                        print("Tên Profile không được để trống.")
                    else:
                        current_account.add_profile(profile_name_input)

            case "4":
                if current_account is None:
                    print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
                else:
                    print("\n--- NÂNG CẤP GÓI CƯỚC ---")
                    print("Các gói khả dụng: Basic, Standard, Premium")
                    new_plan_input = input("Nhập tên gói cước muốn nâng cấp: ").strip()
                    current_account.upgrade_plan(new_plan_input)

            case "5":
                print("\n--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---")
                print(f"Giới hạn Profile hiện tại: {NetflixAccount.max_profiles}")
                limit_str = input("Nhập số lượng Profile tối đa mới: ").strip()
                
                if limit_str.isdigit():
                    new_limit_input = int(limit_str)
                    NetflixAccount.update_max_profiles(new_limit_input)
                else:
                    print("Vui lòng nhập số nguyên hợp lệ.")

            case "6":
                print("Cảm ơn bạn đã sử dụng dịch vụ Netflix!")
                break

            case _:
                print("Vui lòng chọn chức năng hợp lệ từ 1 đến 6.")


main()
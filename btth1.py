# ================== PHÂN TÍCH THIẾT KẾ ==================
# 1. Thuộc tính:
# - bank_name, transaction_fee là Class Attribute vì dùng chung cho mọi tài khoản.
# - account_number, account_name là Instance Attribute vì mỗi tài khoản có dữ liệu riêng.
# - __balance là Private Attribute để đảm bảo tính đóng gói, không cho phép sửa trực tiếp từ bên ngoài.
#
# 2. Property:
# - balance dùng @property để chỉ cho phép đọc số dư.
# - account_name dùng @property và @setter để tự động:
#   + Xóa khoảng trắng thừa.
#   + Chuyển thành chữ in hoa.
#   + Kiểm tra dữ liệu rỗng.
#
# 3. Static Method:
# - validate_account_number() không cần truy cập Class Attribute
#   hoặc Instance Attribute nên dùng @staticmethod.
# - Chỉ kiểm tra dữ liệu đầu vào và trả về True/False.
#
# 4. Class Method:
# - update_transaction_fee() dùng @classmethod vì cần thay đổi
#   transaction_fee cho toàn bộ đối tượng trong hệ thống.
#
# 5. Instance Method:
# - deposit(): nạp tiền vào tài khoản.
# - withdraw(): rút tiền và tính phí giao dịch.
# - display_info(): hiển thị thông tin tài khoản.
#
# 6. Edge Cases:
# - Số tài khoản phải gồm đúng 10 chữ số.
# - Số tiền giao dịch phải > 0.
# - Không được rút quá số dư hiện có.
# - Không được cập nhật tên rỗng.
# - Không cho thao tác khi chưa tạo tài khoản.
# ========================================================
class BankAccount:

    bank_name = "Vietcombank"
    transaction_fee = 2000

    def __init__(self, account_number, account_name):
        self.account_number = account_number
        self._account_name = ""
        self.account_name = account_name
        self.__balance = 0

    @property
    def balance(self):
        return self.__balance

    @property
    def account_name(self):
        return self._account_name

    @account_name.setter
    def account_name(self, new_name):
        if not new_name.strip():
            print("Tên tài khoản không được để trống")
            return

        self._account_name = " ".join(
            new_name.strip().upper().split()
        )

    @staticmethod
    def validate_account_number(account_number):
        return account_number.isdigit() and len(account_number) == 10

    @classmethod
    def update_transaction_fee(cls, new_fee):
        cls.transaction_fee = new_fee

    def deposit(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        self.__balance += amount
        return True

    def withdraw(self, amount):
        if amount <= 0:
            print("Số tiền giao dịch phải lớn hơn 0")
            return False

        total = amount + BankAccount.transaction_fee

        if self.__balance < total:
            print(
                "Giao dịch thất bại. Số dư không đủ để thanh toán số tiền và phí giao dịch"
            )
            return False

        self.__balance -= total
        return True

    def display_info(self):
        print("\n--- THÔNG TIN TÀI KHOẢN ---")
        print(f"Ngân hàng: {BankAccount.bank_name}")
        print(f"Số tài khoản: {self.account_number}")
        print(f"Tên chủ tài khoản: {self.account_name}")
        print(f"Số dư hiện tại: {self.balance:,} VND")
        print(f"Phí giao dịch: {BankAccount.transaction_fee:,} VND")


def create_account():
    print("\n--- MỞ TÀI KHOẢN MỚI ---")

    while True:
        account_number = input(
            "Nhập số tài khoản 10 chữ số: "
        ).strip()

        if BankAccount.validate_account_number(account_number):
            break

        print("Số tài khoản không hợp lệ!")
        print("Số tài khoản phải gồm đúng 10 chữ số.")

    account_name = input(
        "Nhập tên chủ tài khoản: "
    )

    account = BankAccount(
        account_number,
        account_name
    )

    print("Mở tài khoản thành công!")
    print(f"Số tài khoản: {account.account_number}")
    print(f"Tên chủ tài khoản: {account.account_name}")

    return account


def deposit_withdraw(account):

    print("\n--- GIAO DỊCH NẠP / RÚT TIỀN ---")
    print("1. Nạp tiền")
    print("2. Rút tiền")

    choice = input(
        "Chọn loại giao dịch (1-2): "
    )

    try:
        amount = int(
            input("Nhập số tiền giao dịch: ")
        )
    except ValueError:
        print("Số tiền không hợp lệ!")
        return

    if choice == "1":

        if account.deposit(amount):
            print(
                f"Nạp tiền thành công: +{amount:,} VND"
            )
            print(
                f"Số dư mới: {account.balance:,} VND"
            )

    elif choice == "2":

        if account.withdraw(amount):
            print(
                f"Rút tiền thành công: -{amount:,} VND"
            )
            print(
                f"Phí giao dịch: {BankAccount.transaction_fee:,} VND"
            )
            print(
                f"Số dư mới: {account.balance:,} VND"
            )

    else:
        print("Lựa chọn không hợp lệ!")


def update_account_name(account):

    print("\n--- CẬP NHẬT TÊN CHỦ TÀI KHOẢN ---")

    new_name = input("Nhập tên mới: ")

    old_name = account.account_name

    account.account_name = new_name

    if old_name != account.account_name:
        print(
            f"Cập nhật thành công. Tên mới: {account.account_name}"
        )


def update_fee():

    print("\n--- ĐỔI PHÍ GIAO DỊCH HỆ THỐNG ---")

    print(
        f"Phí giao dịch hiện tại: {BankAccount.transaction_fee:,} VND"
    )

    try:
        new_fee = int(
            input("Nhập phí giao dịch mới: ")
        )

        if new_fee < 0:
            print("Phí giao dịch không được âm")
            print(
                f"Phí giao dịch hiện tại vẫn là {BankAccount.transaction_fee:,} VND"
            )
            return

        BankAccount.update_transaction_fee(new_fee)

        print(
            f"Đã cập nhật phí giao dịch toàn hệ thống thành {new_fee:,} VND"
        )

    except ValueError:
        print("Phí giao dịch không hợp lệ!")


def main():

    current_account = None

    while True:

        print("""
===== VIETCOMBANK DIGIBANK SIMULATOR =====
1. Mở tài khoản mới
2. Xem thông tin tài khoản
3. Giao dịch Nạp / Rút tiền
4. Cập nhật Tên chủ tài khoản
5. Đổi phí giao dịch hệ thống
6. Thoát chương trình
==========================================
""")

        choice = input(
            "Chọn chức năng (1-6): "
        )

        match choice:

            case "1":
                current_account = create_account()

            case "2":

                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print(
                        "Vui lòng mở tài khoản ở Chức năng 1 trước."
                    )
                else:
                    current_account.display_info()

            case "3":

                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print(
                        "Vui lòng mở tài khoản ở Chức năng 1 trước."
                    )
                else:
                    deposit_withdraw(current_account)

            case "4":

                if current_account is None:
                    print("Hệ thống chưa có thông tin tài khoản")
                    print(
                        "Vui lòng mở tài khoản ở Chức năng 1 trước."
                    )
                else:
                    update_account_name(current_account)

            case "5":
                update_fee()

            case "6":
                print(
                    "Cảm ơn bạn đã sử dụng Vietcombank Digibank!"
                )
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()
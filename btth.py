from abc import ABC, abstractmethod


class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, employee_code, employee_name):
        self.employee_code = employee_code
        self.employee_name = employee_name
        self.__working_hours = 0


    @property
    def working_hours(self):
        return self.__working_hours

    # Internal method for subclasses
    def _add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.__working_hours += hours

    @property
    def employee_name(self):
        return self.__employee_name

    @employee_name.setter
    def employee_name(self, name):
        self.__employee_name = " ".join(name.strip().upper().split())

    # Operator Overloading
    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours

    @staticmethod
    def validate_employee_code(emp_code):
        return (
            emp_code.startswith("RKE")
            and len(emp_code) == 10
        )

    # Class Method
    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

class Lecturer(BaseEmployee):
    def __init__(self, employee_code, employee_name):
        super().__init__(employee_code, employee_name)
        self.teaching_slots = 0
        self.kpi_progress = 0

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.kpi_progress = progress

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
        )


class AdmissionStaff(BaseEmployee):
    def __init__(
        self,
        employee_code,
        employee_name,
        kpi_target=100000000,
    ):
        super().__init__(employee_code, employee_name)
        self.revenue_generated = 0
        self.kpi_target = kpi_target

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.revenue_generated * 0.05
        )
class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, employee_code, employee_name):
        Lecturer.__init__(
            self,
            employee_code,
            employee_name
        )

        self.revenue_generated = 0
        self.kpi_target = 100000000

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError(
                "Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0"
            )
        self.revenue_generated += progress

    def calculate_salary(self):
        return (
            self.working_hours * self.base_salary_rate
            + self.teaching_slots * 500000
            + self.revenue_generated * 0.05
        )

class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(
            "[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei..."
        )
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: "
            f"{amount:,.0f} VND tới nhân sự {employee.employee_code}."
        )


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(
            "[Hệ thống TCB Corporate]: Đang kết nối tới cổng chi trả Rikkei..."
        )
        print("Xác thực đối tác bằng Duck Typing thành công!")
        print(
            f"Ngân hàng đối tác đã giải ngân thành công số tiền: "
            f"{amount:,.0f} VND tới nhân sự {employee.employee_code}."
        )


def execute_payroll(payment_service, employee, amount):
    try:
        payment_service.transfer_salary(employee, amount)
    except AttributeError:
        print(
            "Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật"
        )


employees = []
current_employee = None


while True:
    print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
    print("1. Tuyển dụng nhân sự mới")
    print("2. Xem thông tin & Kiểm tra MRO")
    print("3. Ghi nhận công nhật & Cập nhật KPI")
    print("4. Tổng hợp quỹ lương")
    print("5. Overloading")
    print("6. Giải ngân lương")
    print("7. Thoát")
    print("==============================================")

    choice = input("Chọn chức năng (1-7): ")
    if choice == "1":
        print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
        print("1. Lecturer")
        print("2. Admission Staff")
        print("3. Hybrid Manager")

        emp_type = input("Chọn loại nhân sự (1-3): ")

        code = input(
            "Nhập mã nhân sự 10 ký tự: "
        ).strip()

        if not BaseEmployee.validate_employee_code(code):
            print(
                "Mã nhân sự không hợp lệ! Phải gồm đúng 10 ký tự và bắt đầu bằng RKE."
            )
            continue

        name = input("Nhập họ và tên: ")

        if emp_type == "1":
            emp = Lecturer(code, name)

        elif emp_type == "2":
            emp = AdmissionStaff(code, name)

        elif emp_type == "3":
            emp = HybridManager(code, name)

        else:
            print("Loại nhân sự không hợp lệ!")
            continue

        employees.append(emp)
        current_employee = emp

        print(
            f"Tuyển dụng {emp.__class__.__name__} thành công!"
        )
        print(
            f"Tên nhân sự: {emp.employee_name}"
        )
    elif choice == "2":
        if current_employee is None:
            print("Chưa có nhân sự nào.")
            continue

        print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
        print(
            f"Loại nhân sự: {current_employee.__class__.__name__}"
        )
        print(
            f"Tổ chức: {current_employee.company_name}"
        )
        print(
            f"Mã nhân sự: {current_employee.employee_code}"
        )
        print(
            f"Họ tên: {current_employee.employee_name}"
        )
        print(
            f"Số giờ làm việc: {current_employee.working_hours}"
        )

        if hasattr(current_employee, "teaching_slots"):
            print(
                f"Số ca dạy: {current_employee.teaching_slots}"
            )

        if hasattr(current_employee, "revenue_generated"):
            print(
                f"Doanh số: {current_employee.revenue_generated:,.0f} VND"
            )

        print("\nMRO:")
        for cls in current_employee.__class__.mro():
            print(cls.__name__)
    elif choice == "3":
        if current_employee is None:
            print("Chưa có nhân sự nào.")
            continue

        print("\n1. Ghi nhận đứng lớp")
        print("2. Cập nhật KPI / Doanh số")

        action = input("Chọn: ")

        try:
            if action == "1":

                if isinstance(
                    current_employee,
                    (Lecturer, HybridManager)
                ):
                    current_employee.conduct_class()

                    print(
                        "Ghi nhận thành công!"
                    )

                else:
                    print(
                        "Chức năng chỉ dành cho Lecturer hoặc Hybrid."
                    )

            elif action == "2":

                value = float(
                    input(
                        "Nhập giá trị KPI/Doanh số: "
                    )
                )

                current_employee.update_kpi(value)

                print(
                    "Cập nhật KPI thành công!"
                )

        except ValueError as e:
            print(e)

    elif choice == "4":
        if current_employee is None:
            print("Chưa có nhân sự nào.")
            continue

        salary = current_employee.calculate_salary()

        print("\n--- CHI TIẾT LƯƠNG ---")
        print(
            f"Nhân sự: {current_employee.employee_name}"
        )
        print(
            f"Tổng lương: {salary:,.0f} VND"
        )
    elif choice == "5":
        if len(employees) < 2:
            print(
                "Cần ít nhất 2 nhân sự."
            )
            continue

        print("\nDanh sách nhân sự:")
        for i, emp in enumerate(employees):
            print(
                f"{i + 1}. {emp.employee_name}"
            )

        try:
            index = int(
                input(
                    "Chọn nhân sự đối ứng: "
                )
            ) - 1

            other = employees[index]

            if current_employee < other:
                print(
                    "A có giờ công ÍT HƠN B"
                )
            else:
                print(
                    "A có giờ công KHÔNG ÍT HƠN B"
                )

            print(
                f"Tổng giờ công: {current_employee + other}"
            )

        except Exception:
            print("Lựa chọn không hợp lệ.")

    elif choice == "6":
        if current_employee is None:
            print("Chưa có nhân sự nào.")
            continue

        print("\n1. Vietcombank")
        print("2. Techcombank")

        bank = input("Chọn: ")

        amount = float(
            input(
                "Nhập số tiền giải ngân: "
            )
        )

        if bank == "1":
            service = VietcombankCorporateService()

        elif bank == "2":
            service = TechcombankCorporateService()

        else:
            service = "invalid"

        execute_payroll(
            service,
            current_employee,
            amount
        )
    elif choice == "7":
        print(
            "Cảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!"
        )
        break

    else:
        print("Lựa chọn không hợp lệ!")
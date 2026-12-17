# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 3
# Question Number: 3.2 - University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"[{self.emp_id}] {self.name} ({self.department})"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        return f"{super().display_info()} - Full-Time | Salary: Rs. {self.calculate_salary():,.2f}"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        return f"{super().display_info()} - Part-Time | Salary: Rs. {self.calculate_salary():,.2f}"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_factor = attendance_factor

    def calculate_salary(self):
        return self.base_salary * self.attendance_factor

    def display_info(self):
        return f"{super().display_info()} - Intern | Salary: Rs. {self.calculate_salary():,.2f}"


def main():
    employees = [
        FullTimeEmployee("E101", "Dr. Aarav Sharma", "CSE", 65000, 12000, 8000, 5000),
        FullTimeEmployee("E102", "Prof. Meera Nair", "ECE", 60000, 10000, 7500, 4000),
        PartTimeEmployee("E201", "Rohan Verma", "Math", 800, 45),
        Intern("E301", "Ananya Das", "CSE", 15000, 0.92),
    ]

    print("=== University Monthly Payroll Report ===")
    total_expenditure = 0.0
    for emp in employees:
        print(emp.display_info())
        total_expenditure += emp.calculate_salary()

    print("-" * 55)
    print(f"Total Monthly Payroll Expenditure: Rs. {total_expenditure:,.2f}")


if __name__ == "__main__":
    main()
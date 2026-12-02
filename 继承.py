# class Computer:
#     def __init__(self, cpu, Memory, hd):
#         self.cpu = cpu
#         self.Memory = Memory
#         self.hd = hd

#     def get_details(self):
#         return f"cpu:{self.cpu}\t内存:{self.Memory}\t硬盘:{self.hd}"

# class PC(Computer):
#     def __init__(self,cpu, Memory, hd, brand):
#         super().__init__(cpu, Memory, hd)
#         self.brand = brand
#     def print_info(self):
#         print(f"品牌：{self.brand}\t{super().get_details()}")

# pc = PC("intel", 21, 1000, "戴尔")
# pc.print_info()

# class Employee:
#     __name = None
#     __monthly_salary = None

#     def __init__(self, name, monthly_salary):
#         self.__name = name
#         self.__monthly_salary = monthly_salary

#     def get_annual(self):
#         return self.__monthly_salary * 12

#     def set_name(self, name):
#         self.__name = name

#     def get_name(self):
#         return self.__name

#     def set_monthly_salary(self, monthly_salary):
#         self.__monthly_salary = monthly_salary

#     def get_monthly_salary(self):
#         return self.__monthly_salary

# class Worker(Employee):
#     def __init__(self, name, monthly_salary, overtime_hours,):
#         super().__init__(name, monthly_salary)
#         self.overtime_hours = overtime_hours

#     def work(self):
#         print(f"{self.get_name()}正在努力工作")


# class Manager(Employee):
#     __bonus = None

#     def __init__(self, name, monthly_salary, bonus):
#         super().__init__(name, monthly_salary)
#         self.__bonus = bonus

#     def manage(self):
#         print(f"{self.get_name()}正在管理团队")


#     def get_annual(self):
#         if self.overtime_hours > 0:
#             return super().get_annual() + self.overtime_hours * 100
#         else:
#             return super().get_annual()

#     def get_annual(self):
#         return super().get_annual() + self.__bonus

# def show_emp_annual(e:Employee):
#     print(f"{e.get_name()}的年薪为：{e.get_annual()}")

# def working(e:Employee):
#     if isinstance(e, Worker):
#         e.work()
#     elif isinstance(e, Manager):
#         e.manage()
#     else:
#         print("未知员工类型")



# #测试
# employee1 = Worker("张三", 5000, 10)
# employee2 = Manager("李四", 8000, 20000)
# show_emp_annual(employee1)
# show_emp_annual(employee2)
# working(employee1)
# working(employee2)

# class Doctor:
#     def __init__(self, name, age, job, gender, sal):
#         self.name = name
#         self.age = age
#         self.job = job
#         self.gender = gender
#         self.sal = sal

#     def __eq__(self, other):
#         if not isinstance(other, Doctor):
#             return False
#         return self.name == other.name and self.age == other.age and self.job == other.job and self.gender == other.gender and self.sal == other.sal
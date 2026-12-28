class Employee:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname

    def __str__(self):
        return "%s %s" % (self.name, self.surname)

print("---------------------------------------")
p = Employee("Tom", "Jones")
print(p)
print("---------------------------------------")

class HourlyEmployee(Employee):
    def __init__(self, name, surname, initial_hours, initial_wage):
        super().__init__(name, surname)
        self.initial_hours = initial_hours
        self.initial_wage = initial_wage

    def payment_calculation(self):
        return self.initial_hours * self.initial_wage

print("---------------------------------------")
hemployee = HourlyEmployee("Katherine", "Papa", 8, 2)
print(hemployee)
print("The wage of the employee is %d euros" % hemployee.payment_calculation())



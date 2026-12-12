class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.salary = salary

    def calculate_bonus(self):
        return 0

class Manager(Employee):
    def calculate_bonus(self):
        return self.salary * 0.2

class Developer(Employee):
    def calculate_bonus(self):
        return self.salary * 0.1

manager = Manager("Elon Musk", 8000)
developer = Developer("Yee Qiang", 5000)

print(f"{manager.name} has a bonus of {manager.calculate_bonus()}")
print(f"{developer.name} has a bonus of {developer.calculate_bonus()}")
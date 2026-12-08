class Person:
    def __init__(self, Name, Age):
        self.name = Name
        self.Age = Age

    def P_dishpley(self):
        print(f"Person created with name: {self.name} and age: {self.Age}.")

    def details(self):
        print("Person Details:")
        print(f"Name: {self.name}")
        print(f"Age: {self.Age}")

class Employee:
    def __init__(self, name, age, employee_id, salary):
        self.__employee_id = employee_id
        self.name = name
        self.age = age
        self.__salary = salary

    def salary(self, amount):
        self.__salary += amount

    def intro(self):
        print(f"Employee created with name: {self.name}, ID: {self.__employee_id}, and salary: {self.__salary}.")

    def details(self):
        print("Employee Details:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.__employee_id}")
        print(f"Salary: {self.__salary}")

class Manager:
    def __init__(self, name, age, employee_id, salary, Department):
        self.__employee_id = employee_id
        self.name = name
        self.age = age
        self.__salary = salary
        self.Department = Department

    def display(self):
        print(f"Manager created with name: {self.name}, age: {self.age}, ID: {self.__employee_id}, salary: {self.__salary}, and department: {self.Department}.")

    def details(self):
        print("Manager Details:")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Employee ID: {self.__employee_id}")
        print(f"Salary: {self.__salary}")
        print(f"Department: {self.Department}")

data = []

print(" --- Python OOP Project: Employee Management System --- ")

while True:

    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit\n")

    Choice = int(input("Enter your Choice: "))
    print("")

    match Choice:

        case 1:
            p1 = Person(input("Enter Name: "), input("Enter Age: "))
            p1.P_dishpley()
            data.append(p1)

        case 2:
            e1 = Employee(
                input("Enter Name: "),
                int(input("Enter Age: ")),
                input("Enter Employee ID: "),
                input("Enter Salary: ")
            )
            e1.intro()
            data.append(e1)

        case 3:
            m1 = Manager(
                input("Enter Name: "),
                int(input("Enter Age: ")),
                input("Enter Employee ID: "),
                input("Enter Salary: "),
                input("Enter Department: ")
            )
            m1.display()
            data.append(m1)

        case 4:
            print("Choose details to show:")
            print("1. Person")
            print("2. Employee")
            print("3. Manager")

            Choice_2 = int(input("Enter your choice: "))
            found = False

            for obj in data:

                if Choice_2 == 1 and isinstance(obj, Person):
                    obj.details()
                    found = True

                elif Choice_2 == 2 and isinstance(obj, Employee):
                    obj.details()
                    found = True

                elif Choice_2 == 3 and isinstance(obj, Manager):
                    obj.details()
                    found = True

            if found == False:
                print("Data does not exist or invalid choice.")

        case 5:
            break

        case _:
            print("Please enter valid choice.")
 
    print("\n--- Choose another operation ---\n")

print("Exiting the system. All resources have been freed.\n")
print("Goodbye!")
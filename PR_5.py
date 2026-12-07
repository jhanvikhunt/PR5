print("--- Python OOP Project: Employee Management Ssytem ---")

class person:
    def __init__(self,name,age=0):
       self.name = name
       self.age = age

    def info(self):
        print(f"\nPerson created with name: {self.name} and age: {self.age}.")

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
                    
class employee:
    def __init__(self,name,age=0,employee_id="",salary=0):
        self.name = name
        self.age = age
        self.__employee_id = employee_id
        self.__salary = salary

    def getter_employee_id(self):
        return self.__employee_id

    def setter_employee_id(self,employee_id):
        self.__employee_id = employee_id

    def getter_salary(self):
        return self.__salary

    def setter_salary(self,salary):
        self.__salary = salary
                
    def __del__(self):
        self.name
        self.age
        self.__employee_id
        self.__salary
                                
    def info(self):
        print(f"Employee created with name: {self.name}, age: {self.age}, ID: {self.__employee_id} and salary: {self.__salary}")

    def display(self):
        print(f"Name:{self.name}")
        print(f"Age:{self.age}")
        print(f"Employee ID:{self.__employee_id}")
        print(f"Salary:{self.__salary}")

class manager(employee):
    def __init__(self, name,age=0,employee_id="",salary=0,department=""):
        super().__init__(name,age,employee_id,salary)
        self.department = department

    def info(self):
        print(f"Manager created with name: {self.name}, age: {self.age}, ID: {self.getter_employee_id()}, Salary: {self.getter_salary()}, and department: {self.department}.")

    def display(self):
        super().display()
        print(f"Department:{self.department}")

while True:
    print("_"*30)
    print("\nChoose an operation:")
    print("1. Create a Person")
    print("2. Create an Employee")
    print("3. Create a Manager")
    print("4. Show Details")
    print("5. Exit")

    choice = int(input("\nEnter your choice:"))

    match(choice):
        case 1:
            print("\n--- Create A Person ---")
            name = input("Enter Your Name:")
            age = int(input("Enter yor age:"))
 
            p1 = person(name,age)
            p1.info()

        case 2:
            print("\n--- Create An Employee ---")

            name = input("Enter Your Name:")
            age = int(input("Enter yor age:"))
            id = int(input("Enter Employee ID:"))
            salary = int(input("Enter Salary:"))

            e1 = employee(name,age,id,salary)
            e1.info()

        case 3:
            print("\n---Create A Manager---")

            name = input("Enter Your Name:")
            age = int(input("Enter yor age:"))
            employee_id = int(input("Enter Employee ID:"))
            salary = int(input("Enter Salary:"))
            department = input("Enter Department:")

            m1 = manager(name,age,employee_id,salary,department)
            m1.info()     

        case 4:
            print("--- Show Details ---")
            print("\nChoose details to show:")
            print("1. Person")
            print("2. Employee")
            print("3. Manager")

            choice_no = int(input("Enter your choice: "))

            match choice_no :
                case 1:
                    print("\n-- Person Details --")
                    p1.display()

                case 2:
                    print("\n-- Employee Details --")
                    e1.display()

                case 3:
                    print("\n-- Manager Details --")
                    m1.display()

                case _:
                    print("\nInvalid choice!")

        case 5:
            print("\nExiting the system. All resources have been freed.")
            print("Goodbye!\n")
            break

        case _:
            print("\nInvalid Choice!")
                    
            
                    

    


            
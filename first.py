#Niraj kumar hero of python 
class Student:

    college = "MMDU"

    def __init__(self, name, age):
        self.name = name
        self._age = age

    def __str__(self):
        return f"Name : {self.name}, Age : {self._age}"

    def __repr__(self):
        return f"Student('{self.name}', {self._age})"

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value >= 0:
            self._age = value
        else:
            print("Invalid Age")

    @classmethod
    def change_college(cls, new_college):
        cls.college = new_college

    @staticmethod
    def is_adult(age):
        return age >= 18


while True:

    print("\n====== DAY 11 MENU ======")
    print("1. Create Student")
    print("2. Show College")
    print("3. Change College")
    print("4. Check Adult")
    print("5. Update Age")
    print("0. Exit")

    choice = input("Enter Choice : ")

    if choice == "1":

        name = input("Enter Name : ")
        age = int(input("Enter Age : "))

        s = Student(name, age)

        print(s)
        print(repr(s))

    elif choice == "2":

        print("College :", Student.college)

    elif choice == "3":

        new = input("New College : ")

        Student.change_college(new)

        print("Updated Successfully")

    elif choice == "4":

        age = int(input("Enter Age : "))

        if Student.is_adult(age):
            print("Adult")
        else:
            print("Minor")

    elif choice == "5":

        s = Student("Niraj",20)

        new_age = int(input("Enter New Age : "))

        s.age = new_age

        print(s)

    elif choice == "0":
        break

    else:
        print("Invalid Choice")
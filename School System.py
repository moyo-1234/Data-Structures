class Schooling:
    def __init__(self, Name, Year, School,Student_ID):
        self.name = Name
        self.year = Year
        self.school = School
        self.__student_id = Student_ID
    def display(self):
        print(f"My name is {self.name} I am in Year {self.year} and I go to {self.school} and here is my ID number {self.__student_id}")

Me = Schooling("Moyo", "8", "Saint Nicks","8765")
Me.display()
print(Me.name)
print(Me.year)
print(Me.school)
print(Me.__student_id)
A = Schooling("James", "7", "Davenant","76839")
A.display()
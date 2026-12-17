class Person:
	def __init__(self, name, age):
		self.name = name
		self.age = age

	def introduce(self):
		print(f"My name is {self.name} and I am {self.age} years old.")

class Student(Person):
	def __init__(self,name, age, student_id):
		super().__init__(name, age)
		self.student_id = student_id

	def introduce(self):
		super().introduce()
		print(f"My student ID is {self.student_id}")
		
person1 = Person("bahlil", 18)
person1.introduce()

person1 = Student("jokowi", 60, 253030392)
person1.introduce()
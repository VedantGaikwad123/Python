class Person :
    def __init__(self , name, gender, age):
        self.name = name
        self.gender = gender
        self.age = age

    def display(self):
        print(self.name , self.gender , self.age) 

class Student(Person):
    def __init__(self , name , gender , age , branch):
        Person.__init__(self , name , gender , age )
        self.branch = branch
    
    def display(self):
        super().display()
        print(self.branch)

s1 = Student('Steve' , 'M' , 24 ,"Computer")
s1.display()
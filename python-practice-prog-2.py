from abc import ABC, abstractmethod

class Person(ABC):
    @abstractmethod
    def get_gender(self):
        pass

class Male(Person):
    def get_gender(self):
        print("Male")
    
class Female(Person):
    def get_gender(self):
        print("Female")

male = Male()
female = Female()
try:
    person = Person()
except TypeError:
    print("Person is an abstract class")

male.get_gender()
female.get_gender()
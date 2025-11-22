class Base:
    def __init__(self):
        self.a = "GeeksforGeeks"
        self.__c = "GeeksforGeeks"
class Derived(Base):
    def __init__(self):
        super().__init__()
        print("Calling private member of base class: ")
        print(self._Base__c)
obj1 = Base()
print(obj1.a)
obj2 = Derived()

class Test:
    def f1(self): #instance method
        self.a = 10
    @staticmethod
    def f2():
        print("hello")
    @classmethod
    def f3(cls):
        cls.x=5

def fun():
    print("Non member function")

t1 = Test()
t1.b=11
t1.f1() #f1(t1)

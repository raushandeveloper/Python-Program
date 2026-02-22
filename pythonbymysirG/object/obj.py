class Test:
    x=10
    def f1():
        m1=4
        def __init__(self,a):
            self.a=a

t1 = Test(3)
t2 = Test(5)
print(t1)

#All variable names in above code
#x,m1,a,t1.a,t1,t2 | f1,__init__,Test,self 
#x --- class object variable 
#m1 -- local variable
#a --- local variable
#t1.a -- Instance object variable
#t2.a -- Instance object variable
#t1 -- global variable
#t2 -- global variable
#self -- local variable
#test -- global variable
#f1 -- variable to represent function object
#__init__ -- variable to represent function object

class A:
    def f1(self):
        pass
class B:
    def f2(self):
        pass
class C(A,B):
    def f3(self):
        pass
    
obj=C()
print(C.mro())
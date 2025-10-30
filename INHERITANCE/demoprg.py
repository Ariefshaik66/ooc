# class A:
#     def f1(self):
#         return "from class A"
# class B(A):
#     def f1(self):
#         print(super().f1())
#         return "from class B"
#     def f4(self):
#         return "from class b"
# class C(A):
#     def f3(self):
#         return "from class c"
# obj=B()
# print(obj.f1())


class mobile:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def printdata(self):
        print(f'name={self.name} price={self.price}')
class Product(mobile):
    def __init__(self, name, price,brand):
        super().__init__(name, price)
        self.brand=brand
    def printdata(self):
        print(f'name={self.name} price={self.price} brand={self.brand}')

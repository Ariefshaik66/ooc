# l=[1,2,3,4]
# d={'a':222,'b':333}
# s='joe'
# print(len(l))
# print(len(d))
# print(len(s))


# def add(a,b):
#     return a+b
# print(add(10,34))
# print(add(3.4,8.4))
# print(add('hi','arief'))
# print(add([2,3],[4,5]))


# class dog:
#     def sound(self):
#         return 'bark'
# class cat:
#     def sound(self):
#         return 'meow'
# for p in [dog(),cat()]:
#     print(p.sound())
    
    
class elctronics:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def get_price(self):
        tax=0.12
        return (tax*self.price)+self.price
class groceries:
    def __init__(self,name,price):
        self.name=name
        self.price=price
    def get_price(self):
        tax=0.05
        return (tax*self.price)+self.price
class clothing:
    def __init__(self,name,price):
        self.price=price
        self.name=name
    def get_price(self):
        tax=0.1
        return (tax*self.price)+self.price
prd=[elctronics('laptop',50000), groceries('tomato',1000)]
for p in prd:
    msg='name={} price={} after tax={:.2f}'.format(p.name,p.price,p.get_price())
    msg1=f'name={p.name} price=RS.{p.price}/- after tax{p.get_price()}'
    print(msg1)
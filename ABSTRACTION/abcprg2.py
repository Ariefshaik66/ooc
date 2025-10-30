from abc import ABC,abstractmethod

class Payment:
    @abstractmethod
    def payment(self):
        pass
    def printbill(self):
        return 'bill'
class cash(Payment):
    def payment(self):
        return 'paid via cash'
class upi(Payment):
    def payment(self):
        return 'paid via Upi'
for p in [cash(),upi()]:
    print(p.payment())
    print(p.printbill())
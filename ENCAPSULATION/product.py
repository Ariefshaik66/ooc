class Product:
    id=10
    name='mobile'
    price=30000
    qty=10
    __discount=0.1
    def __prd_qty(self):
        return self.price*self.qty
    def dsp(self):
        msg='name: {} price: {} qty: {} discount: {}'.format(self.name,self.price,self.qty,self.__discount)
        data=self.__prd_qty()
        print(data)
        return msg

prd=Product()
print(prd.dsp())
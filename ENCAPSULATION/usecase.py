class ProductCrud():
    def __init__(self):
        self.products=[]
    def add_prd(self,id,name,price):
        self.id=id
        self.name=name
        self.price=price
        prd={
            'id':self.id,
            'name':self.name,
            'price':self.price 
        }
        self.products.append(prd)
    def printprd(self):
        return self.products
    def updateprd(self,id,price=None):
        for p in self.products:
            if p['id']==id:
                p['price']=price
        return self.printprd()
    def deleteprd(self,id):
        for p in self.products:
            if p['id']==id:
                self.products.remove(p)
        print('{} product deleted'.format(id))
    def sortprd(self,price):
        self.products.sort(key=lambda x: x[by])
        return self.printprd()
        
a=ProductCrud()
a.add_prd(1,'laptop',23000)
a.add_prd(2,'mobile',87000)
a.add_prd(3,'buds',2300)
print(a.printprd())
print(a.updateprd(1,235344))
a.deleteprd(3)
print(a.printprd())
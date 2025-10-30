class person:
    name='arief'
    __age=21
    gender='male'
    print(__age)             # can only be called inside the function
    def __display(self):
        print(self.name,self.age,self.gender)
p1=person()
print(p1.name)



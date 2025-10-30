# class Student:
#     name ='steve'
#     id=1
#     @classmethod
#     def dsp(cls):
#         print("class method")
# Student.dsp()
# print(Student.id)


class Student:
    colgname='RV'
    def __init__(self,id,name,course):
        self.name=name
        self.id=id
        self.course=course
    def dsp(self):
        dsp='stdname={} stdid={} stdcouse={} college name={}'.format(self.course,self.id,self.name,Student.colgname)
        return dsp
    
s1=Student(100,'joe','cse')
s2=Student(101,'arief','agri')
s3=Student(102,'gopi','law')
msg='{} {} {}'.format(s1.dsp(),s2.dsp(),s3.dsp())
print(msg)
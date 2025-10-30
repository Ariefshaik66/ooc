# def f1():
#     l=[i for i in range(5)]
#     return l    #all elements are stored in the memory
# print(f1())


def ge_f1():
    for i in range(5):
        yield i
d=ge_f1()
print(next(d))
print(next(d))
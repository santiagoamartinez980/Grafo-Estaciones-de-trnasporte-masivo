def f(x, lst=[]):
    lst.append(x)
    return lst

print(f(1))
print(f(2, []))
print(f(3))

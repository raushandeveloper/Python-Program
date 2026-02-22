def swap(a, b):
    temp = a
    a = b
    b = temp
    return a, b  
x, y = 2, 3
print("Before swap:", x, y)
x, y = swap(x, y)
print("After swap:", x, y)



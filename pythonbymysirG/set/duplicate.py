# l1= [12,45,34,23,12,23,45]
# l1 = (set(l1))
# print(l1)

l1=list(set([int(x) for x in input("Enter the numbers separated by comma:").split(',')]))
print(l1)
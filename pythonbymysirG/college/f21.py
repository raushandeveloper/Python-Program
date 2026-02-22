# import math
# a = int(input("Enter the number A:"))
# b = int(input("Enter the number B:"))

# gcd = math.gcd(a,b)
# print(gcd)

A=int(input("Enter the number A:"))
B=int(input("Enter the number B:"))

while B!=0:
  A,B=B,A%B
print("GCD is",A)
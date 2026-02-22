# def fibo(num):
#     if num == 0 or num == 1:
#         return 1
#     else:
#         return fibo(num - 1) + fibo(num - 2)

# num = int(input("Enter the number: "))
# print(fibo(num))

num = int(input("Enter the number of terms:"))
a,b = 0,1
print("Fibonacci series:")

for i in range(num):
  print(a,end=" ")
  a,b = b, a+b




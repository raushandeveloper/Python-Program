def factorial(num):
    if num< 0:
        print("Factorial is not defined for negative numbers.")
    elif num ==0  or num == 1:
        return 1
    else:
        return num*factorial(num-1)
    
num = int(input("Enter the number:"))
result = factorial(num)
print("factorial of",num,"=",result)

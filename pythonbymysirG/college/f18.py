num = int(input("Enter a number: "))
original = num
n = len(str(num))  # number of digits
sum = 0

while num > 0:
    digit = num % 10
    sum += digit ** n  #sum= sum+
    num = num // 10
    
if sum == original:
    print("The number is an Armstrong number.")
else:
    print("The number is not an Armstrong number.")

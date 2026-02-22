def prime(num):
  if num<2:
    print("Not a prime no")
    return
  else:
    for i in range(2,num):
      if num%i==0:
        print("Not A Prime no")
        return
    print("prime no")

num = int(input("Enter the number:"))
prime(num)

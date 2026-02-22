A=int(input("Enter the first no:"))
B=int(input("Enter the second no:"))
l= A if A>B else B
while l<=A*B:
    if l%A==0 and l%B==0:
        print("LCM is: ",l)
        break
    l+=1

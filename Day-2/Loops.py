#Prime numbers and their sum

n= int(input("Enter a number: "))
total= 0

for n in range(2, n+1): 
    count= 0
    for i in range(2, n):
        if n % i == 0:
            count+=1
    if count==0:
        print(n, " is a Prime Number")
        total+= n
    else:
        print("Not a Prime Number")

print("Sum of prime numbers: ", total) 


#Fibonacci Series
nums= int(input("Enter number for Fibonacci Series: ")) 
a=0
b=1
if nums <= 0:
    print('Invalid')
elif nums ==1:
    print("Series: ", a)

for i in range(nums):
    print(a, end=" ")
    a,b= b, a+b  
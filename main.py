# program to find the sum of first n natural numbers
n = int(input("enter the number whose sum you want to find:"))
sum = 0
#iterating through the loop to find the sum of first n natural numbers
for i in range (1,n+1):
    sum = sum + i
    print("the sum of first ",i,"numbers is",sum)
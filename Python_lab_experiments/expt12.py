#using while loop  
# Program to find the sum of digits of a number
n = int(input("Enter an integer: ")) 
sum = 0 
temp = n
while temp > 0:   
  digit = temp % 10 
  sum += digit  
  temp //= 10  
print("The sum of digits of", n, "is:", sum) 

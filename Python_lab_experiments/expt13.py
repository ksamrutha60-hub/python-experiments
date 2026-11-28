#using function 
# Function to check if a number is prime
def is_prime(num):   
  if num <= 1:       
     return False   
   for i in range(2, int(num**0.5) + 1): 
      if num % i == 0:       
         return False   
   return True 
# Read a positive integer N 
N = int(input("Enter a positive integer N: ")) 
print("Prime numbers less than,”, N,  “are:") 
# Check each number from 2 to N-1 
for number in range(2, N):  
  if is_prime(number):  
      print(number, end=" ") 

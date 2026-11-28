Step 1: Create a module
Save this as fibonacci_module.py 
# fibonacci_module.py 
def fibonacci(n):  
  """ 
  Function to generate Fibonacci series up to n terms. 
  Returns a list containing the series. 
  """   
  series = [] 
  a, b = 0, 1  
  for _ in range(n): 
     series.append(a)  
     a, b = b, a + b  
  return series 
Step 2: Main program to use the module 
# main_program.py 
# Import the fibonacci function from the module 
from fibonacci_module import fibonacci 
# Read number of terms from user
n = int(input("Enter the number of terms for Fibonacci series: ")) 
# Generate Fibonacci series 
series = fibonacci(n) 
# Display the series
print("Fibonacci series up to", n, "terms:") 
print(series) 

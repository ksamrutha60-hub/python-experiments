star pattern:-
n = int(input("Enter the number of lines: ")) 
for i in range(1, n + 1):   
# each value of i = one line    
for j in range(1, i + 1):  
# print * for each column    
print("*", end=" ") 
print()                     # move to the next line 

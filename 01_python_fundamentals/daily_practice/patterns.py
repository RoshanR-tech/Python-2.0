for i in range(1,6):
    for j in range(1,i+1):
        print(i,end=" ")
    print()     #basic number triangle with row value 


for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()      #basic number with column value


for i in range(1, 6):
    for j in range(1, i + 1):
        print("*", end=" ")
    print()  #basic star triangle pattern


for i in range(5,0,-1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()  #Reverse star triangle pattern


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ") 
        
    for j in range(i):
        print("*",end=" ")
    print()      #Right aligned star triangle pattern


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    
    for j in range(2*i-1):
        print("*",end=" ")
    print()     #pyramid pattern 


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
        
    for j in range(2*i-1):
        print("*",end=" ")
    print()
for i in range(4,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
        
    for j in range(2*i-1):
        print("*",end=" ")
    print()       #diamond pattern
        
   
for i in range(5,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
        
    for j in range(2*i-1):
        print("*",end=" ")
    print()
        
for i in range(2,6):
    for j in range(5-i):
        print(" ",end=" ")
        
    for j in range(2*i-1):
        print("*",end=" ")
    
    print()    #Hour glass pattern 


for i in range(1,6):
    for j in range(i):
        val=(i*(i-1))//2+j+1
        print(val,end=" ")
    print()      #Floyd's Triangle (Consecutive Numbers, Advanced number pattern):


for i in range(1,5):
    for j in range(i):
        letter = chr(65+j)
        val = 65 + (i*(i - 1))//2+j
        print(chr(val),end=" ")
    print()         #Floyd's Triangle (Consecutive letters):


for i in range(1,6):
    for j in range(i):
        letter = chr(65+j)
        print(letter,end=" ")
    print()      #Alphabet pattern 


n=5
for i in range(n):
    for j in range(n):
        if i==0 or i==n-1 or j==0 or j==n-1:
            print("*",end=" ")
        else :
            print(" ",end=" ")
    print() #Hollow pattern 


n = int(input("Enter a number: "))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end=" ")
    for j in range(2*i-1):
        if j == 0 or j == 2*i-2 or i == n :
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()                         #Hollow pyramid 


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    for j in range(2*i-1):
        if j==0 or j==2*i-2:
            print("*",end=" ")
        else : 
            print(" ",end=" ")
    print()
    
for i in range(4,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
    for j in range(2*i-1):
        if j==0 or j==2*i-2:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()                       #hollow diamond 


n = 5

for i in range(1, n+1):


    for j in range(i):
        if j == 0 or j == i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")


    for j in range(2*(n-i)):
        print(" ", end=" ")


    for j in range(i):
        if j == 0 or j == i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()


for i in range(n-1, 0, -1):


    for j in range(i):
        if j == 0 or j == i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")


    for j in range(2*(n-i)):
        print(" ", end=" ")


    for j in range(i):
        if j == 0 or j == i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    print()                       #hollow butterfly pattern 


n = int(input("Enter your number: "))
for i in range(n):
    for j in range(n):
        if (i<=j or i+j<=n-1) and (i>=j or i+j>=n-1):
            print("*",end=" ")
        else :
            print(" ",end=" ")
            
    print()                     #butterfly pattern


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
        
    val = 1 
    for j in range(i):
        print(f"{val:4}",end=" ")
        val = val*(i-1-j)//(j+1)
    print()                       #pascal's triangle pattern  

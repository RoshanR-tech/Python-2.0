for i in range(1,6):
    for j in range(i):
        print("*",end=" ")
    print()                #basic star pattern 


for i in range(5,0,-1):
    for j in range(,i):
        print("*",end=" ")
    print()


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
        
    for j in range(i):
        print("*",end=" ")
    print()


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    
    for j in range(2*i-1):
        print("*",end=" ")
    print()


for i in range(5,0,-1):
    for j in range(5-i):
        print(" ",end=" ")
    
    for j in range(2*i-1):
        print("*",end=" ")
    print()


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
    print()


for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")     #diff number
    print()


for i in range(1,6):
    for j in range(1,i+1):
        print(i,end=" ")     #same number
    print()
       

#Final coding test 
#lev 1 
for i in range(1,6):
    for j in range(1,6):
        print(j,end=" ")
    print()                     #square pattern 


for i in range(1,6):
    for j in range(1,i+1):
        print(j,end=" ")
    print()                    #basic number triangle 


#lev 2 
for i in range(5,0,-1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()                   #basic inverted triangle 


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
        
    for j in range(1,i+1):
        print(j,end=" ")
    print()                   #basic pyramid pattern 


#lev 3
n = int(input("Enter a number: "))
for i in range(n):
    for j in range(n):
        if i == 0 or i == n-1 or j == 0 or j == n-1 :
            print("*",end=" ")
        else: 
            print(" ",end=" ")
    print()                               #Hollow square 


n = int (input("Enter a number: "))
for i in range(n):
    for j in range(n):
        if i==j or i+j==n-1 :
            print("*",end=" ")
        else:
            print(" ",end=" ")
            
    print()                   #x pattern 


#lev 4  
n = int(input("Enter your number: "))
for i in range(n):
    for j in range(n):
        if (i<=j or i+j<=n-1) and (i>=j or i+j>=n-1):
            print("*",end=" ")
        else :
            print(" ",end=" ")
            
    print()               #butter fly pattern 


n = int(input("Enter a number: "))
for i in range(1,n+1):
    for j in range(5-i):
        print(" ",end=" ")
    for j in range(2*i-1):
        if i==n or j==0 or j==2*i-2 :
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()                     #hollow pattern 


#lev 5 
for i in range(1,6):
    for j in range(i):
        val = (i*(i-1))//2+j+1
        print(val,end=" ")
    print()                    #floyd's triangle 


for i in range(1,6):
    for j in range(5-i):
        print(" ",end=" ")
    
    val = 1 
    for j in range(i):
        print(f"{val:4}",end=" ")
        val = val * (i-1-j)//(j+1)
    print()                    #pascal's triangle 

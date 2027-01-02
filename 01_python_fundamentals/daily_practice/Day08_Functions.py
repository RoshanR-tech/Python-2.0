def welcome():
    print("Python 2.0")
    print("Welocome to day 8 of python 2.0")
welcome()              #basic function calling 


def welcome():
    print("Python 2.0")
    print("Welocome to day 8 of python 2.0")
welcome()             
welcome()
welcome()            #function is called thrice , so it prints everything thrice 


def about_me():
    print("Roshan.R")
    print("CSE")
    print("Get better at programming")
    
about_me()            #personal information 


def addition():
    print(2+2)
def subtraction():
    print(5-2)
def multiplication():
    print(2*2)          
    
addition()
subtraction()
multiplication()              #basic math using function calling


n=int(input("enter a number: "))
m = int(input("enter a number: "))
def add():
    print(n+m)
def sub():
    print(n-m)
def mul():
    print(n*m)

mul()
add()
sub()                    #output depends on the order of function calling 


n = int(input("enter your number: "))
def pos():
    if n > 0 :
        print("Positive")
    elif n<0 :
        print("negative")
    else :
        print("Zero")
        
pos()
def eve():
    if n%2==0 :
        print("even")
    else :
        print("odd")
        
eve()
def sqr():
    print(n*n)
    
sqr()              #number analyser 


def tot():
    count = 0
    total = 0
    while count < 5:
        n = int(input("Enter your marks: "))
        count += 1
        total += n
    print(total)
    return total, count


def avg(total, count):
    avg = total / count
    print(f"{avg:.2f}")
    return avg


def res(avg):
    if avg >= 35:
        print("pass")
    else:
        print("fail")


total, count = tot()
average = avg(total, count)
res(average)                         #Student marks analysis system 


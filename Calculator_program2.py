#This is another way i craeted a calculator using functions

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    if (b == 0):
        print("Zero division is not possible")
    else :
        return a/b

def flt(a,b):
    return a//b

def exp(a,b):
    return a**b

print("=== Calculator ===")
while (True):

    x = int(input("Enter your First number :- "))
    y = int(input("Enter your Second number :- "))
    op = input("Enter a Arithmetic operator that you want to use (+,-,*,**,/,//) :- ")

    if (op == "+"):
        print("Sum is :- ",add(x,y))

    elif (op == "-"):
        print("Difference is :- ",sub(x,y))

    elif (op == "*"):
        print("Product is :- ",mul(x,y))

    elif (op == "**"):
        print("Exponent of first value is :- ",exp(x,y))

    elif (op == "/"):
        print("Division is :- ",div(x,y))

    elif (op == "//"):
        print("Float division is :- ",flt(x,y))

    else :
        print("Enter a correct arithmetic operator (+,-,*,**,/,//)")

    user = input("If you want to continue the calculation and Y if not Enter N (Y/N) :- ").upper()
    if (user != "Y"):
        break
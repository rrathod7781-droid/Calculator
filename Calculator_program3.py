#This is another way i created a calculator using functions & call by dictionary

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

operators = {
    "+" : add,
    "-" : sub,
    "*" : mul,
    "**" : exp,
    "/" : div,
    "//" : flt
}
print("=== Calculator ===")
while True:
    x = int(input("Enter your First number :- "))
    y = int(input("Enter your Second number :- "))
    op = input("Enter a Arithmetic operator that you want to use (+,-,*,**,/,//) :- ")

    if op not in operators:
        print("Enter a valid arithmetic operator (+,-,*,**,/,//)")
        continue

    cal = operators[op](x, y)
    print("Calculation is :- ", cal)

    user = input("If you want to continue the calculation enter Y, otherwise enter N (Y/N) :- ").upper()
    if user != "Y":
        break
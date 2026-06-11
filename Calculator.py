print("=== Calculator ===")
while(True):
    a = int(input("Enter a number :- "))
    b = int(input("Enter a number :- "))
    op = input("Enter a operator (+,-,*,/,//,**) : ")
    match (op):
        case "+":
            print("Sum is :- ",a+b)
        case "-":
            print("Difference is :- ",a-b)
        case "*":
            print("Product is :-  ",a*b)
        case "/":
            if (b == 0):
                raise Exception("Divide by Zero is not possible")
            else:
                print("Division is :- ",a/b)
        case "//":
            print("Float division is :- ",a//b)
        case "**":
            print("Power of a is :- ",a**b)
        case _:
            print("Enter correct Oprator Symbol")

    user = input("You want to continue Calculation if Yes type (Y) else type N for No (Y/N) :- ").upper()
    if (user != "Y"):
        break
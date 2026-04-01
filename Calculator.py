def calculator(number1, number2, operation):
    if operation == "+":
        result = number1 + number2
    elif operation == "-":
        result = number1 - number2
    elif operation == "*":
        result = number1 * number2
    elif operation == "/":
        result = number1 / number2
    elif operation == "**":
        result = number1 ** number2
    else:
        result = "Incorrect operation sign"
    print(result)
    return(result)

#number1 = float(input("Introduce the first number: "))
#number2 = float(input("Introduce the second number: "))
#operation = input("Introduce an operation sign(+,-,*,/): ")
#print("result:", calculator(number1, number2, operation))
   

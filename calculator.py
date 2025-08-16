#Functions
#Add
def add(num1,num2):
    return num1 + num2
#Subtract
def subtract(num1,num2):
    return num1 - num2
#Multiply
def multiply(num1,num2):
    return num1 * num2
#Divide
def divide(num1,num2):
    if num2 == 0:
        return "Error! Divison By 'ZERO'."
    return num1/num2

#Main Calculator
def calculator():
    print("Welcome To The Basic Calculator!")
    print("Operations Available, Please Choose An Operation: ")
    print("1. Addition(+)")
    print("2. Subtraction(-)")
    print("3. Multiplication(*)")
    print("4. Divison(/)")
    print("5. Exit")

    while True:
        #Get User Input
        choice = input("\n Please Enter The Operation Number.")

        #Check If User Wants To Exit
        if choice == 5:
            print("Thank You For Using Our Basic Calculator. Goodbye!")
        
        #Invalid Operation Choice
        if choice not in ("1,2,3,4,5"):
            print("Invalid Input! Please Enter Number Between 1 to 5.")
            continue

        #Get Operations
        num1 = float(input("Please Enter Your First Number: "))
        num2 = float(input("Please Enter Your Second Number: "))

        #Performing The Calculation Based On The User's Request
        if choice == 1:
            print(f"{num1}+{num2}={add(num1,num2)}")
        elif choice == 2:
            print(f"{num1}-{num2}={subtract(num1,num2)}")
        elif choice == 3:
            print(f"{num1}*{num2}={multiply(num1,num2)}")
        else:
            print(f"{num1}/{num2}={divide(num1,num2)}")
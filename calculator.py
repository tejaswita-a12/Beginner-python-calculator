#build a calculator
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

#ask for bodmas
print("1. Addition")
print("2. Substraction")
print("3. Multiply")
print("4. Divide")

#operate the system to do the following
choice = input("Choose an operation (1-4): ")

if choice == "1":
    print("Answer = ", num1+num2 )
elif choice == "2":
    print("Answer = ", num1-num2)
elif choice == "3":
    print("Answer = ", num1*num2)
elif choice == "4":
    if num2 !=0:
       print("Answer = ", num1/num2)
    else:
        print("CANNOT DIVIDE BY ZERO")


else:
    print("INVALID ENTRY")

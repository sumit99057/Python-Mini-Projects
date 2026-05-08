'''
# without save history
def sum(x, y):
    return x + y

def sub(x, y):
    return x - y

def mul(x, y):
    return x * y

def div(x, y):
    if y == 0:
        return "Error! Any no not divisible by Zero(0)"
    return x / y

def main():
    
    print("---Simple Python Calculator---")
    print("Choose Operator")

    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiplication (*)")
    print("4. Division(/)")

    while True:
        choice = input("Enter Choice no (1/2/3/4) or 'q' to quite: ")

        if choice.lower() == 'q':
            print("Calculator band ho raha hai. Bye!")
            break 
        
        if choice in ('1','2','3','4'):
            try:
                num1 = float(input("please enter your first number: "))
                num2 = float(input("please enter your second number: "))

                if choice == '1':
                    print(f"Result: {num1} + {num2} = {sum(num1,num2)}")

                elif choice == '2':
                    print(f"Result: {num1} - {num2} = {sub(num1, num2)}")
                
                elif choice == '3':
                    print(f"Result: {num1} * {num2} = {mul(num1, num2)}")

                elif choice == '4':
                    print(f"Result: {num1} / {num2} = {div(num1, num2)}")

            except ValueError:
                print("Invalid input! Please enter no.")
        
        else:
            print("Wrong choice! please valid choice no.")

if __name__ == "__main__":
    main() 
'''

# save history 
History = []

def add(x, y):
    return x + y
def sub(x, y):
    return x - y
def mul(x, y):
    return x * y
def div(x, y):
    if y == 0:
        return "Any number not divisible by Zero(0)"
    return x / y
def power(x, y):
    return x ** y

def main():

    print("---simple python calculator---")
    print("choose operator")

    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (**)")
    print("6. Show History")
    
    while True:
        choice = input("Enter your choice (1-6) or 'q' to quiet: ").lower()

        if choice == 'q':
            print("Calculator band kiya ja raha hai. Thank You")
            break

        if choice == '6':
            print("\n---Calculation history---")
            if not History:
                print("Abhi koi history nahi hai.")
            else:
                for item in History:
                    print(item)
            continue 
        
        if choice in ('1','2','3','4','5'):
            try:
                num1 = float(input("Enter your first number: "))
                num2 = float(input("Enter your second number: "))
                if choice == '1':
                    res = add(num1, num2)
                    op = "+"
                elif choice == '2':
                    res = sub(num1, num2)
                    op = "-"
                elif choice == '3':
                    res = mul(num1, num2)
                    op = "*"
                elif choice == '4':
                    res = div(num1, num2)
                    op = "/"
                elif choice == '5':
                    res = power(num1, num2)
                    op = "**"

                result = f"{num1} {op} {num2} = {res}"
                print(f"Result: {result}")

                if "Error" not in str(res):
                    History.append(result)

            except ValueError:
                print("Invalid number! please enter the number.")

        else:
            print("Wrong choice! please choose correct number (1-6).")

if __name__ == "__main__":
    main()              
# Ask the user for the operation
operation = input("Would you like to do Addition, Subtraction, Multiplication, or Division? \n").strip().lower().title()

# Validate user input
while operation not in ["Addition", "Subtraction", "Multiplication", "Division"]:
    print("\nInvalid syntax on one of your inputs.")
    operation = input("Would you like to do Addition, Subtraction, Multiplication, or Division? \n").strip().lower().title()

print(f"You selected {operation} ")

# Ask for numbers
first_number = input("\nEnter your first number\n")
second_number = input("Enter your second number\n")

# Validate numbers using try/except
float_check = False
while not float_check:
    try:
        first_number = float(first_number)
        second_number = float(second_number)
        float_check = True
    except ValueError:
        print("Invalid syntax on one of your inputs.")
        first_number = input("\nEnter your first number\n")
        second_number = input("Enter your second number\n")

output = 0
if operation == "Addition":
    output = float(first_number) + float(second_number)
elif operation == "Subtraction":
    output = float(first_number) - float(second_number)
elif operation == "Multiplication":
    output = float(first_number) * float(second_number)
elif operation == "Division":
    output = float(first_number) / float(second_number)

if output.is_integer():
    output = int(output)

print(f"The answer is: {output} ")
quit()





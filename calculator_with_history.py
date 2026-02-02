HISTORY_FILE = "history.txt"

# Show history
def show_history():
    try:
        with open(HISTORY_FILE, 'r') as file:
            lines = file.readlines()
        if len(lines) == 0:
            print("No history found!")
        else:
            for line in reversed(lines):
                print(line.strip())
    except FileNotFoundError:
        print("No history file found yet!")

# Clear history
def clear_history():
    with open(HISTORY_FILE, 'w') as file:
        pass
    print('History cleared...')

# Save calculation to history
def save_to_history(equation, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(equation + " = " + str(result) + "\n")

# Perform calculation
def calculate(user_input):
    parts = user_input.split()
    if len(parts) != 3:
        print('Invalid input. Use format: number operator number (e.g. 8 + 8)')
        return
    
    try:
        num1 = float(parts[0])
        op = parts[1]
        num2 = float(parts[2])
    except ValueError:
        print("Invalid numbers entered.")
        return

    if op == "+":
        result = num1 + num2
    elif op == "-":
        result = num1 - num2
    elif op == "*":
        result = num1 * num2
    elif op == "/":
        if num2 == 0:
            print('Cannot divide by zero')
            return
        result = num1 / num2
    else:
        print('Invalid Operator. Use only + - * /')
        return

    # Convert float like 16.0 to int 16
    if int(result) == result:
        result = int(result)

    print("Result:", result)
    save_to_history(user_input, result)

# Main loop
def main():
    print('------- SIMPLE CALCULATOR (Type history, clear or exit) -------')
    while True:
        user_input = input("Enter calculation (+ - * /) or command (history, clear, exit): ").strip().lower()
        if user_input == 'exit':
            print('GOODBYE.....')
            break
        elif user_input == 'history':
            show_history()
        elif user_input == 'clear':
            clear_history()
        else:
            calculate(user_input)

# Run program
main()
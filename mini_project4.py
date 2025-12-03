HISTORY_FILE='calculation_history.txt'
def save_calculation(expression, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(f"{expression} = {result}\n")
def load_calculations():
    try:
        with open(HISTORY_FILE, 'r') as file:
            return file.readlines()
    except FileNotFoundError:
        return []
def clear_history():
    open(HISTORY_FILE, 'w').close()
def print_history():
    calculations = load_calculations()
    if not calculations:
        print("No calculation history found.")
    else:
        print("Calculation History:")
        for line in calculations:
            print(line.strip())
def calculator():
    print("Welcome to the Calculator with History!")
    while True:
        print("\nOptions:")
        print("1. Perform a calculation")
        print("2. View calculation history")
        print("3. Clear calculation history")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == '1':
            expression = input("Enter a mathematical expression (e.g., 2 + 2): ").strip()
            try:
                result = eval(expression)
                print(f"Result: {result}")
                save_calculation(expression, result)
            except Exception as e:
                print(f"Error evaluating expression: {e}")
        elif choice == '2':
            print_history()
        elif choice == '3':
            clear_history()
            print("Calculation history cleared.")
        elif choice == '4':
            print("Exiting the calculator. Goodbye!")
            break
        else:
            print("Invalid option. Please choose again.")
if __name__ == "__main__":
    calculator()
HISTORY_FILE='calculation_history.txt'
def save_calculation(expression, result):
    with open(HISTORY_FILE, 'a') as file:
        file.write(f"{expression} = {result}\n")
def load_calculations():
    try:
        with open(HISTORY_FILE, 'r') as file:
            return file.readlines()
    except FileNotFoundError:
        return []
def clear_history():
    open(HISTORY_FILE, 'w').close()
def print_history():
    calculations = load_calculations()
    if not calculations:
        print("No calculation history found.")
    else:
        print("Calculation History:")
        for line in calculations:
            print(line.strip())
def calculator():
    print("Welcome to the Calculator with History!")
    while True:
        print("\nOptions:")
        print("1. Perform a calculation")
        print("2. View calculation history")
        print("3. Clear calculation history")
        print("4. Exit")
        choice = input("Choose an option (1-4): ").strip()
        if choice == '1':
            expression = input("Enter a mathematical expression (e.g., 2 + 2): ").strip()
            try:
                result = eval(expression)
                print(f"Result: {result}")
                save_calculation(expression, result)
            except Exception as e:
                print(f"Error evaluating expression: {e}")
        elif choice == '2':
            print_history()
        elif choice == '3':
            clear_history()
            print("Calculation history cleared.")
        elif choice == '4':
            print("Exiting the calculator. Goodbye!")
            break
        else:
            print("Invalid option. Please choose again.")
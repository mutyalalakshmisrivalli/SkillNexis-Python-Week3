class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero.")
        return a / b


def main():
    calculator = Calculator()
    print("--- CALCULATOR ---")
    try:
        first = float(input("Enter first number: "))
        second = float(input("Enter second number: "))
        print("1. Add  2. Subtract  3. Multiply  4. Divide")
        choice = input("Choose an operation: ").strip()

        if choice == "1":
            result = calculator.add(first, second)
        elif choice == "2":
            result = calculator.subtract(first, second)
        elif choice == "3":
            result = calculator.multiply(first, second)
        elif choice == "4":
            result = calculator.divide(first, second)
        else:
            print("Invalid operation.")
            return

        print(f"Result: {result:g}")
    except ValueError:
        print("Invalid input. Please enter numeric values.")
    except ZeroDivisionError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()

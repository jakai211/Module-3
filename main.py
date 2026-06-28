
from app.calculator import Calculator


def run():

    calc = Calculator()

    print("Simple Calculator")
    print("Type 'quit' to exit.\n")

    while True:

        operation = input("Operation (+ - * /): ")

        if operation.lower() == "quit":
            break

        try:
            num1 = float(input("First number: "))
            num2 = float(input("Second number: "))

            answer = calc.calculate(operation, num1, num2)

            print(f"Answer: {answer}\n")

        except ValueError:
            print("Invalid input.\n")

        except ZeroDivisionError:
            print("Cannot divide by zero.\n")


if __name__ == "__main__":
    repl()

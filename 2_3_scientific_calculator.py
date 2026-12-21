# Name: ____________________
# Roll Number: ____________________
# Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice, a, b=None):
    if choice == "1":
        return a + b
    if choice == "2":
        return a - b
    if choice == "3":
        return a * b
    if choice == "4":
        return a / b
    if choice == "5":
        return a ** b
    if choice == "6":
        if a < 0:
            raise NegativeSqrtError("Cannot find real square root of a negative number.")
        return math.sqrt(a)
    if choice == "7":
        return math.log(a)
    if choice == "8":
        return math.sin(math.radians(a))
    if choice == "9":
        return math.cos(math.radians(a))
    if choice == "10":
        return math.tan(math.radians(a))
    raise ValueError("Invalid operation.")

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
    print("6.Square root 7.Natural log 8.Sin 9.Cos 10.Tan 0.Exit")
    choice = input("Choose operation: ")
    if choice == "0":
        break

    try:
        a = float(input("Enter first number/angle: "))
        b = None
        if choice in {"1", "2", "3", "4", "5"}:
            b = float(input("Enter second number: "))
        result = calculate(choice, a, b)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except ValueError as error:
        print("Input error:", error)
    except OverflowError:
        print("Error: Result is too large.")
    else:
        print("Result:", result)
        history.append({"operation": choice, "first": a, "second": b, "result": result})
    finally:
        print("Audit status: Calculation attempt completed.")

print("\nValid calculation history:")
for item in history:
    print(item)
print("Total valid calculations:", len(history))

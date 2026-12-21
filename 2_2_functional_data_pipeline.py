# Name: ____________________
# Roll Number: ____________________
# Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operations = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return 1 if n <= 1 else n * factorial(n - 1)

def recursive_sum(values):
    return 0 if not values else values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(name="Student"):
    global operations
    operations += 1
    print("Hello,", name)

def show_details(name, course):
    global operations
    operations += 1
    print(f"Name: {name}, Course: {course}")

def pipeline(numbers):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    print("After removing negatives:", clean)
    print("Even numbers:", evens)
    print("Even values after 10% discount:", discounted)
    print("Squares of even values:", squared)

while True:
    print("\n1. Fibonacci  2. Factorial  3. Recursive list sum")
    print("4. Recursive binary search  5. Function arguments/scope")
    print("6. Lambda-map-filter pipeline  0. Exit")
    choice = input("Enter choice: ")

    try:
        if choice == "1":
            n = int(input("Enter n: "))
            if n < 0 or n > 30:
                print("Enter n between 0 and 30.")
            else:
                print([fibonacci(i) for i in range(n)])
        elif choice == "2":
            print("Factorial:", factorial(int(input("Enter a non-negative number: "))))
        elif choice == "3":
            nums = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(nums))
        elif choice == "4":
            nums = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Target: "))
            print("Sorted list:", nums)
            print("Index:", binary_search(nums, target))
        elif choice == "5":
            greet()
            greet(input("Enter your name: "))
            show_details(course="Python", name=input("Enter your name: "))
            print("Global operation count:", operations)
        elif choice == "6":
            nums = list(map(float, input("Enter numbers separated by spaces: ").split()))
            pipeline(nums)
        elif choice == "0":
            print("Program ended.")
            break
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Input error:", error)

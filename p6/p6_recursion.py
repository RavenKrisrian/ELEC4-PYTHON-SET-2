# Name: Raven Kristian Abarintos
# Section: IV-BSIT C
# Activity: P6
# Date: 2026-11-15

# Base case: factorial of 0 or 1 is 1. Recursive call: n * factorial(n - 1).
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Base case: fibonacci(0) is 0 and fibonacci(1) is 1.
# Recursive call: fibonacci(n - 1) + fibonacci(n - 2).
def fibonacci(n):
    if n == 0: return 0
    if n == 1: return 1
    return fibonacci(n - 1) + fibonacci(n - 2)

# Base case: sum_numbers(0) is 0. Recursive call: n + sum_numbers(n - 1).
def sum_numbers(n):
    if n == 0:
        return 0
    return n + sum_numbers(n - 1)

# Base case: an empty list has no match. Recursive call: search the remaining list.
def search(items, target):
    if not items:
        return False
    if items[0] == target:
        return True
    return search(items[1:], target)

def main():
    print("RECURSION TOOLKIT")
    print("Name: Raven Kristian Abarintos | Section: IV-BSIT C")
    while True:
        print("\n1. Factorial\n2. Fibonacci sequence\n3. Sum from 1 to n\n4. Recursive list search\n5. Exit")
        choice = input("Choose: ").strip()
        if choice == "5": break
        if choice in ("1", "2", "3"):
            try:
                n = int(input("Enter a non-negative integer (0-30): "))
                if not 0 <= n <= 30:
                    print("Enter a value from 0 to 30.")
                    continue
            except ValueError:
                print("Enter a whole number.")
                continue
            if choice == "1": print(f"{n}! = {factorial(n)}")
            elif choice == "2":
                terms = [fibonacci(i) for i in range(n)]
                print(f"First {n} Fibonacci terms:", terms)
            else: print(f"Sum from 1 to {n} = {sum_numbers(n)}")
        elif choice == "4":
            items = input("Enter list items separated by commas: ").split(",")
            items = [item.strip() for item in items]
            target = input("Value to search for: ").strip()
            print("Found:", search(items, target))
        else: print("Invalid choice.")

if __name__ == "__main__":
    main()

### Unit 1: Python Fundamentals, Strings & Tuples

#### `Unit_1/q1_1_number_theory_pattern.py`
# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 1
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite
import math


def get_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Invalid integer. Please try again.")


def prime_check_and_factors(n):
    if n <= 1:
        print(f"{n} is not a prime number.")
        return
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    print(f"{n} is {'a PRIME' if is_prime else 'NOT a prime'} number.")

    factors = []
    temp = n
    d = 2
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    print(f"Prime factors of {n}: {factors}")


def armstrong_and_palindrome(n):
    if n < 0:
        print("Please enter a non-negative integer for Armstrong/Palindrome checks.")
        return
    s = str(n)
    power = len(s)
    armstrong_sum = sum(int(ch) ** power for ch in s)
    print(f"{n} is {'an' if armstrong_sum == n else 'NOT an'} Armstrong number.")
    print(f"{n} is {'a' if s == s[::-1] else 'NOT a'} Palindrome.")


def gcd_lcm(a, b):
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    gcd_val = x
    lcm_val = abs(a * b) // gcd_val if gcd_val != 0 else 0
    print(f"GCD({a}, {b}) = {gcd_val}")
    print(f"LCM({a}, {b}) = {lcm_val}")


def numeric_pyramid(rows):
    if rows <= 0:
        print("Rows must be a positive integer.")
        return
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end="")
        for j in range(i - 1, 0, -1):
            print(j, end="")
        print()


def main():
    while True:
        print("\n=== Number Theory & Pattern Suite ===")
        print("1. Prime Check & Prime Factors")
        print("2. Armstrong & Palindrome Verification")
        print("3. GCD & LCM Calculation")
        print("4. Numeric Pyramid Pattern")
        print("5. Future Feature (Placeholder)")
        print("0. Exit")

        choice = input("Enter choice (0-5): ").strip()

        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("Invalid choice. Re-prompting...")
            continue

        if choice == "0":
            print("Exiting program. Goodbye!")
            break
        elif choice == "1":
            n = get_int("Enter an integer: ")
            prime_check_and_factors(n)
        elif choice == "2":
            n = get_int("Enter a non-negative integer: ")
            armstrong_and_palindrome(n)
        elif choice == "3":
            a = get_int("Enter first integer: ")
            b = get_int("Enter second integer: ")
            gcd_lcm(a, b)
        elif choice == "4":
            rows = get_int("Enter number of rows: ")
            numeric_pyramid(rows)
        elif choice == "5":
            # Placeholder for future option
            pass
            print("This feature is under development.")


if __name__ == "__main__":
    main()
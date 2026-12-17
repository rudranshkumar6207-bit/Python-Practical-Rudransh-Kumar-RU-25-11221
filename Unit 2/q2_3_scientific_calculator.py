# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 2
# Question Number: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when attempting square root of a negative number."""
    pass


def main():
    history = []
    while True:
        print("\n=== Scientific Calculator ===")
        print("1. Add   2. Subtract   3. Multiply   4. Divide")
        print("5. Power 6. Sqrt       7. Log10      8. Sin (deg)")
        print("9. History             0. Exit")
        choice = input("Select operation: ").strip()

        if choice == "0":
            print("Exiting calculator.")
            break
        if choice == "9":
            print("\n--- Calculation History ---")
            for idx, entry in enumerate(history, 1):
                print(f"{idx}. {entry}")
            continue

        result = None
        expr = ""
        try:
            if choice in {"1", "2", "3", "4", "5"}:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                if choice == "1":
                    result, expr = a + b, f"{a} + {b}"
                elif choice == "2":
                    result, expr = a - b, f"{a} - {b}"
                elif choice == "3":
                    result, expr = a * b, f"{a} * {b}"
                elif choice == "4":
                    result, expr = a / b, f"{a} / {b}"
                elif choice == "5":
                    result, expr = math.pow(a, b), f"{a} ^ {b}"
            elif choice in {"6", "7", "8"}:
                a = float(input("Enter number: "))
                if choice == "6":
                    if a < 0:
                        raise NegativeSqrtError("Cannot compute square root of a negative number.")
                    result, expr = math.sqrt(a), f"sqrt({a})"
                elif choice == "7":
                    if a <= 0:
                        raise ValueError("Logarithm input must be positive.")
                    result, expr = math.log10(a), f"log10({a})"
                elif choice == "8":
                    result, expr = math.sin(math.radians(a)), f"sin({a} deg)"
            else:
                print("Invalid option selected.")
                continue
        except NegativeSqrtError as e:
            print(f"[Custom Error] {e}")
        except ZeroDivisionError:
            print("[Error] Division by zero is not allowed.")
        except OverflowError:
            print("[Error] Result is too large (OverflowError).")
        except ValueError as e:
            print(f"[ValueError] {e}")
        else:
            record = f"{expr} = {result:.6g}"
            history.append(record)
            print(f"Result: {record}")
        finally:
            print(f"[Audit Status] Attempt completed. Total valid calculations: {len(history)}")


if __name__ == "__main__":
    main()
# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 2
# Question Number: 2.1 - Modular Retail Inventory & Billing System

import datetime
import billing_utils as bu

inventory = {
    "P101": {"name": "Wireless Mouse", "price": 750.0, "stock": 15, "category": "Electronics"},
    "P102": {"name": "USB-C Cable", "price": 300.0, "stock": 30, "category": "Accessories"},
    "P103": {"name": "Notebook Pack", "price": 250.0, "stock": 25, "category": "Stationery"},
    "P104": {"name": "Mechanical Keyboard", "price": 2800.0, "stock": 8, "category": "Electronics"},
    "P105": {"name": "Water Bottle", "price": 450.0, "stock": 20, "category": "Lifestyle"},
}

promotional_categories = {"Electronics", "Lifestyle"}


def display_inventory():
    print("\n--- Store Inventory ---")
    print(f"{'Code':<6} {'Name':<22} {'Category':<14} {'Price':>8} {'Stock':>6}")
    for code, info in inventory.items():
        print(f"{code:<6} {info['name']:<22} {info['category']:<14} {info['price']:>8.2f} {info['stock']:>6}")


def main():
    cart = []
    purchased_categories = set()

    while True:
        display_inventory()
        code = input("\nEnter product code to add (or 'done' to checkout): ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("Invalid product code.")
            continue
        try:
            qty = int(input("Enter quantity: "))
        except ValueError:
            print("Quantity must be an integer.")
            continue

        item = inventory[code]
        if qty <= 0 or qty > item["stock"]:
            print(f"Invalid quantity. Available stock: {item['stock']}")
            continue

        item["stock"] -= qty
        line_total = item["price"] * qty
        cart.append({"code": code, "name": item["name"], "qty": qty, "price": item["price"], "total": line_total})
        purchased_categories.add(item["category"])
        print(f"Added {qty} x {item['name']} to cart.")

    if not cart:
        print("Cart is empty. No invoice generated.")
        return

    subtotal = sum(c["total"] for c in cart)
    discount = bu.calculate_discount(subtotal)
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    grand_total = bu.round_grand_total(taxable + gst)

    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print("\n" + "=" * 52)
    print(f"{'RETAIL INVOICE':^52}")
    print(f"Date/Time: {now}")
    print("=" * 52)
    for c in cart:
        print(f"{c['name']:<22} {c['qty']} x {c['price']:>7.2f} = {c['total']:>9.2f}")
    print("-" * 52)
    print(f"Subtotal       : {subtotal:>10.2f}")
    print(f"Discount       : -{discount:>9.2f}")
    print(f"GST (18%)      : +{gst:>9.2f}")
    print(f"Grand Total    : {grand_total:>10.2f} (rounded)")
    print("=" * 52)

    print("\n--- Category Set Analytics ---")
    print(f"Purchased Categories : {purchased_categories}")
    print(f"Promo Matches        : {purchased_categories & promotional_categories}")
    print(f"Missed Promo Cats    : {promotional_categories - purchased_categories}")


if __name__ == "__main__":
    main()
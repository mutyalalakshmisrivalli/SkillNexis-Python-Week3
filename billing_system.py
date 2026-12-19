class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def subtotal(self):
        return self.price * self.quantity


class Bill:
    def __init__(self, tax_rate=0.05):
        self.products = []
        self.tax_rate = tax_rate

    def add_product(self, product):
        self.products.append(product)

    def display_bill(self):
        print("\n" + "=" * 55)
        print("                 CUSTOMER BILL")
        print("=" * 55)
        print(f"{'Product':<20}{'Price':>10}{'Qty':>7}{'Amount':>12}")
        print("-" * 55)
        subtotal = 0
        for product in self.products:
            amount = product.subtotal()
            subtotal += amount
            print(f"{product.name:<20}{product.price:>10.2f}{product.quantity:>7}{amount:>12.2f}")
        tax = subtotal * self.tax_rate
        total = subtotal + tax
        print("-" * 55)
        print(f"{'Subtotal':>39} Rs. {subtotal:>8.2f}")
        print(f"{'Tax (5%)':>39} Rs. {tax:>8.2f}")
        print(f"{'Grand Total':>39} Rs. {total:>8.2f}")
        print("=" * 55)


def main():
    bill = Bill()
    print("--- OOP BILLING SYSTEM ---")
    print("Enter product details. Type 'done' as the product name to finish.")
    while True:
        name = input("\nProduct name: ").strip()
        if name.lower() == "done":
            break
        if not name:
            print("Product name cannot be empty.")
            continue
        try:
            price = float(input("Price (Rs.): "))
            quantity = int(input("Quantity: "))
            if price < 0 or quantity <= 0:
                print("Price must be non-negative and quantity must be positive.")
                continue
            bill.add_product(Product(name, price, quantity))
        except ValueError:
            print("Enter a valid price and whole-number quantity.")

    if bill.products:
        bill.display_bill()
    else:
        print("No products were added. No bill generated.")


if __name__ == "__main__":
    main()

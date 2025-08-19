from models import Product, LineItem,Transaction
from grocery_store_app.models import Product
from grocery_store_app import services
from grocery_store_app.utils import prompt_int, prompt_float

def menu():
    while True:
        print("\n--- Grocery Store Menu ---")
        print("1. Add Product")
        print("2. Add Stock")
        print("3. Purchase Items")
        print("4. Show Reports")
        print("5. Exit")
        choice = input("Choose option: ")

        try:
            if choice == "1":
                name = input("Product name: ")
                price = prompt_float("Price: ")
                stock = prompt_int("Stock qty: ")
                tax = prompt_float("Tax%: ")
                category = input("Category: ") or "General"
                p = Product(name, price, stock, tax, category)
                services.upsert_product(p)
                print("Product added/updated!")

            elif choice == "2":
                name = input("Product name: ")
                qty = prompt_int("Qty to add: ")
                services.add_stock(name, qty)
                print("Stock updated!")

            elif choice == "3":
                items = []
                while True:
                    name = input("Product name (or blank to finish): ")
                    if not name:
                        break
                    qty = prompt_int("Qty: ")
                    li = services.make_lineitem(name, qty)
                    items.append(li)
                bill = services.purchase(items)
                print("\nBill Summary:")
                for li in bill["items"]:
                    print(f"{li['qty']}x {li['product']} = {li['total']}")
                print(f"Grand Total: {bill['grand_total']}")

            elif choice == "4":
                services.show_reports()

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid choice!")
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    menu()

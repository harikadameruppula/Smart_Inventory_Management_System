inventory = {}

categories = set()

LOW_STOCK_LIMIT = 10

def add_product():
    print("\n--- Add New Product ---")
    prod_id = input("Enter Product ID: ")
    
    if prod_id in inventory:
        print("Error: This Product ID already exists!")
        return

    name = input("Enter Product Name: ")
    category = input("Enter Category: ")
    qty = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))
    supplier = input("Enter Supplier: ")

    inventory[prod_id] = {
        "name": name,
        "category": category,
        "qty": qty,
        "price": price,
        "supplier": supplier
    }
    
    categories.add(category)
    print("Product added successfully!")

def update_inventory():
    print("\n--- Update Inventory ---")
    prod_id = input("Enter Product ID to update: ")

    if prod_id not in inventory:
        print("Product not found!")
        return

    print("1. Update Quantity")
    print("2. Update Price")
    choice = input("What do you want to update? (1/2): ")

    if choice == "1":
        new_qty = int(input("Enter new quantity: "))
        inventory[prod_id]["qty"] = new_qty
        print("Quantity updated!")
    elif choice == "2":
        new_price = float(input("Enter new price: "))
        inventory[prod_id]["price"] = new_price
        print("Price updated!")
    else:
        print("Invalid choice.")


def search_product():
    print("\n--- Search Product ---")
    query = input("Enter Product ID or Name to search: ").lower()
    
    results = []

    for prod_id, info in inventory.items():
        
        if query == prod_id.lower() or query in info["name"].lower():
            # tuple: fixed snapshot of product data
            product_tuple = (prod_id, info["name"], info["category"], info["qty"], info["price"])
            results.append(product_tuple)

    if not results:
        print("No matching products found.")
    else:
        print("\nSearch Results Found:")
        for item in results:
            print(f"ID: {item[0]} | Name: {item[1]} | Category: {item[2]} | Stock: {item[3]} | Price: ${item[4]}")


def display_inventory():
    print("\n--- Current Inventory ---")
    if not inventory:
        print("Inventory is empty.")
        return

    print("ID         | Name                 | Category        | Qty      | Price     ")
    print("-" * 75)
    for prod_id, info in inventory.items():
        print(f"{prod_id:<10} | {info['name']:<20} | {info['category']:<15} | {info['qty']:<8} | ${info['price']:.2f}")

def low_stock_alert():
    print("\n--- Low Stock Alerts ---")
    found = False
    for prod_id, info in inventory.items():
        if info["qty"] < LOW_STOCK_LIMIT:
            print(f"Low Stock Warning: {info['name']} (ID: {prod_id}) has only {info['qty']} left.")
            found = True
    if not found:
        print("All items are sufficiently stocked.")

def out_of_stock_alert():
    print("\n--- Out of Stock Alerts ---")
    found = False
    for prod_id, info in inventory.items():
        if info["qty"] == 0:
            print(f"Out of Stock: {info['name']} (ID: {prod_id}) is completely empty!")
            found = True
    if not found:
        print("No items are out of stock.")

def category_management():
    print("\n--- Category Management ---")
    if not categories:
        print("No categories tracked yet.")
    else:
        print("Registered Categories:")
        for cat in categories:
            print(f"- {cat}")

def inventory_report():
    print("\n--- Inventory Report ---")
    if not inventory:
        print("Nothing to report.")
        return

    total_items = 0
    total_value = 0.0
    
    for info in inventory.values():
        total_items += info["qty"]
        total_value += (info["qty"] * info["price"])

    print(f"Total Unique Products: {len(inventory)}")
    print(f"Total Items in Stock  : {total_items}")
    print(f"Total Inventory Value : ${total_value:.2f}")

def delete_product():
    print("\n--- Delete Product ---")
    prod_id = input("Enter Product ID to delete: ")

    if prod_id in inventory:
        del inventory[prod_id]
        print("Product removed from inventory.")
    else:
        print("Product ID not found.")

def main():
    
    inventory["P1"] = {"name": "Laptop", "category": "Electronics", "qty": 5, "price": 899.99, "supplier": "Dell"}
    inventory["P2"] = {"name": "Notebook", "category": "Stationery", "qty": 0, "price": 2.50, "supplier": "Mead"}
    categories.add("Electronics")
    categories.add("Stationery")

    while True:
        print("\n=== SMART INVENTORY MENU ===")
        print("1. Add Product")
        print("2. Update Inventory")
        print("3. Search Product")
        print("4. Display Inventory")
        print("5. Low Stock Alert")
        print("6. Out of Stock Alert")
        print("7. Category Management")
        print("8. Inventory Report")
        print("9. Delete Product")
        print("0. Exit")
        
        choice = input("\nEnter your choice (0-9): ")
        
        if choice == "1":
            add_product()
        elif choice == "2":
            update_inventory()
        elif choice == "3":
            search_product()
        elif choice == "4":
            display_inventory()
        elif choice == "5":
            low_stock_alert()
        elif choice == "6":
            out_of_stock_alert()
        elif choice == "7":
            category_management()
        elif choice == "8":
            inventory_report()
        elif choice == "9":
            delete_product()
        elif choice == "0":
            print("Exiting application. Goodbye!")
            break
        else:
            print("Invalid choice, please select 0 through 9.")

if __name__ == "__main__":
    main()
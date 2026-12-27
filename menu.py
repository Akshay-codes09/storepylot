
from categories import (
    add_category, get_categories,
    rename_category, delete_category
)
from products import add_product, get_products
while True:
    print("\n1. Add category")
    print("2. View categories")
    print("3. Rename")
    print("4. Delete")
    print("5. Exit")
    print("6. Add product 7. View product")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Category name: ").strip()
        if name:
            add_category(name)
        else:
            print("Name cannot be empty")
    elif choice == "2":
        for category_id, name in get_categories():
            print(category_id, name)
    elif choice == "3":
        category_id = input("Category ID: ")
        new_name = input("New name:").strip()
        if new_name:
            rename_category(category_id, new_name)
        else:
            print("Name cannot be empty")
    elif choice == "4":
        delete_category(input("Category ID:"))
    elif choice == "5":
            break
    elif choice == "6":
        for category_id, name in get_categories():
            print(category_id, name)
        name = input("Product name: ").strip()
        category_id = input("Category ID: ")
        sku = input("SKU: ").strip()
        try:
            buy = float(input("Purchase price (Rs): "))
            sell = float(input("Selling price (Rs): "))
        except ValueError:
            print("Price must be a number")
            continue
        if name and sku:
            add_product(name, category_id, sku, buy, sell)
        else:
            print("Name and SKU are required")
    elif choice == "7":
        for row in get_products():
            print(row[0], row[1], row[2], row[3], row[4] / 100)
    
    else:
        print("Invalid choice")
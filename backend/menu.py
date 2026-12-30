from backend.categories import (
    add_category, get_categories,
    rename_category, delete_category
)
from backend.products import add_product, get_products, update_price, remove_product, get_inventory, get_low_stock
from backend.suppliers import add_supplier, get_suppliers, update_supplier, remove_supplier 
from backend.purchase import add_purchase, get_purchases
from backend.sale import add_sale, get_sales
from backend.returns import add_return, get_returns 
from backend.expenses import add_expense, get_expenses, delete_expense
from backend.dashboard import get_dashboard
while True:
    print("\n1. Add category  2. View  3. Rename  4. Delete  5. Exit")
    print("6. Add product  7. View products  8. Change price  9. Remove") 
    print(" 10. Add supplier  11. View suppliers  12. Update supplier  13. Remove supplier" )
    print("14. Add purchase  15. Add sale 16. View sales History")
    print("17. View Return History 18. View Purchase History 19. View Inventory 20. View Low Stock")
    print("21. Add expense 22. View expenses 23. Delete expense")
    print("24. Dashboard")
    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Category name: ").strip()
        if name:
            add_category(name)
    elif choice == "2":
        for category_id, name in get_categories():
            print(category_id, name)
    elif choice == "3":
        category_id = input("Category ID: ")
        new_name = input("New name: ").strip()
        if new_name:
            rename_category(category_id, new_name)
    elif choice == "4":
        delete_category(input("Category ID: "))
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
    elif choice == "7":
        for row in get_products():
            print(row[0], row[1], row[2], row[3], row[4] / 100, "stock:", row[5])
    elif choice == "8":
        product_id = input("Product ID: ")
        try:
            update_price(product_id, float(input("New price (Rs): ")))
        except ValueError:
            print("Price must be a number")
    elif choice == "9":
        remove_product(input("Product ID: "))
    elif choice == "10":
        name = input("Supplier name: ").strip()
        phone = input("Phone: ").strip()
        address = input("Address: ").strip()
        if name:
            add_supplier(name, phone, address)
    elif choice == "11":
        for row in get_suppliers():
            print(row[0], row[1], row[2], row[3])
    elif choice == "12":
        supplier_id = input("Supplier ID: ")
        name = input("New name: ").strip()
        phone = input("New phone: ").strip()
        address = input("New address: ").strip()
        if name:
            update_supplier(supplier_id, name, phone, address)
    elif choice == "13":
        remove_supplier(input("Supplier ID: "))  
    elif choice == "14":
        supplier_id = input("Supplier ID: ")
        product_id = input("Product ID: ")
        try:
            quantity = int(input("Quantity: "))
            unit_cost = float(input("Cost per item (Rs): "))
        except ValueError:
            print("Enter numbers only")
            continue
        add_purchase(supplier_id, product_id, quantity, unit_cost)  
    elif choice == "15":
        product_id = input("Product ID: ")
        try:
            quantity = int(input("Quantity: "))
        except ValueError:
            print("Enter a number")
            continue
        add_sale(product_id, quantity, "Cash")
    elif choice == "16":
        for row in get_sales():
            print(
            "Sale ID:", row[0],
            "| Date:", row[1],
            "| Product:", row[2],
            "| Quantity:", row[3],
            "| Total: Rs.", row[4] / 100,
            "| Payment:", row[5]
        )
    elif choice == "17":
        for row in get_returns():
            print(
            "Return ID:", row[0],
            "| Sale ID:", row[1],
            "| Date:", row[2],
            "| Product ID:", row[3],
            "| Quantity:", row[4],
            "| Condition:", row[5],
            "| Refund: Rs.", row[6] / 100
        )
    elif choice == "18":
        for row in get_purchases():
            print(
            "Purchase ID:", row[0],
            "| Supplier:", row[1],
            "| Date:", row[2],
            "| Product:", row[3],
            "| Quantity:", row[4],
            "| Unit Cost: Rs.", row[5] / 100,
            "| Total: Rs.", row[6] / 100
        )
    elif choice == "19":
        for row in get_inventory():
            print(
            "Product ID:", row[0],
            "| Name:", row[1],
            "| Category:", row[2],
            "| SKU:", row[3],
            "| Selling Price: Rs.", row[4] / 100,
            "| Stock Quantity:", row[5],
            "| Purchase Price: Rs.", row[6] / 100
        )
    elif choice == "20":
        for row in get_low_stock():
            print(
            "LOW STOCK REPORT",
            "Product ID:", row[0],
            "| Name:", row[1],
            "| SKU:", row[2],
            "| Stock Quantity:", row[3]
        )
    elif choice == "21":
        description = input("Expense description: ").strip()
        try:
            amount = float(input("Amount (Rs): "))
        except ValueError:
            print("Enter a number")
            continue
        if description:
            add_expense(description, amount)
    elif choice == "22":
        for row in get_expenses():
            print(
            "Expense ID:", row[0],
            "| Title:", row[1],
            "| Category:", row[2],
            "| Amount: Rs.", row[3] / 100,
            "| Date:", row[4],
            "| Description:", row[5]
        )
    elif choice == "23":    
     expense_id = int(input("Expense ID: "))
     delete_expense(expense_id)  
    elif choice == "24":
        data = get_dashboard()

    print("\n===== STOREPYLOT DASHBOARD =====")
    print("Total Products:", data[0])
    print("Total Suppliers:", data[1])
    print("Total Sales: Rs.", data[2] / 100)
    print("Total Purchases: Rs.", data[3] / 100)
    print("Total Expenses: Rs.", data[4] / 100)
    print("Total Refunds: Rs.", data[5] / 100)
    print("Inventory Value: Rs.", data[6] / 100)
else:
        print("Invalid choice")
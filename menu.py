from categories import (
    add_category, get_categories,
    rename_category, delete_category
)
while True:
    print("\n1. Add category")
    print("2. View categories")
    print("3. Rename")
    print("4. Delete")
    print("5. Exit")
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

    else:
        print("Invalid choice")
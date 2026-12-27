from categories import add_category, get_categories

while True:
    print("\n1. Add category")
    print("2. View categories")
    print("3. Exit")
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
        break
    else:
        print("Invalid choice")
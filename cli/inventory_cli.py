import requests

BASE_URL = "http://127.0.0.1:5000"


def view_inventory():
    response = requests.get(f"{BASE_URL}/inventory")
    items = response.json()

    if not items:
        print("\nNo inventory items found.\n")
        return

    print("\nInventory")
    print("-" * 50)

    for item in items:
        print(f"ID: {item['id']}")
        print(f"Name: {item['name']}")
        print(f"Barcode: {item['barcode']}")
        print(f"Quantity: {item['quantity']}")
        print(f"Price: {item['price']}")
        print(f"Category: {item['category']}")
        print("-" * 50)


def add_item():
    name = input("Name: ")
    barcode = input("Barcode: ")
    quantity = int(input("Quantity: "))
    price = float(input("Price: "))
    category = input("Category: ")

    response = requests.post(
        f"{BASE_URL}/inventory",
        json={
            "name": name,
            "barcode": barcode,
            "quantity": quantity,
            "price": price,
            "category": category
        }
    )

    print(response.json())


def delete_item():
    item_id = input("Enter Item ID: ")

    response = requests.delete(f"{BASE_URL}/inventory/{item_id}")

    print(response.json())


def menu():

    while True:

        print("\nInventory Management System")
        print("1. View Inventory")
        print("2. Add Item")
        print("3. Delete Item")
        print("4. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            view_inventory()

        elif choice == "2":
            add_item()

        elif choice == "3":
            delete_item()

        elif choice == "4":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    menu()
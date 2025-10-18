"""Project
You are tasked with creating a simple inventory management system for a market. The system should allow users
to add, update, view, and remove items from the inventory. Each item in the inventory will have
 a name, price, quantity, and category.
Functionality:
Add Item: Create a function add_item that allows users to add a new item to the inventory.
 Users should input the name, price, quantity, and category of the item.
Update Item: Implement a function update_item that allows users to update the details of
an existing item in the inventory. Users should be able to update the price, quantity,
 and category of the item.
View Inventory: Develop a function view_inventory that displays all items in the
inventory along with their details (name, price, quantity, and category).
Remove Item: Create a function remove_item that allows users to remove an item from the
 inventory based on its name.
Search by Category: Implement a function search_by_category that allows users to search
 for items in the inventory based on their category. The function should display all items
 belonging to the specified category.
Project Structure:
Define a list inventory to store the items in the market inventory. Each item should be
represented as a dictionary with keys for name, price, quantity, and category.
Implement the functions add_item, update_item, view_inventory, remove_item, and
search_by_category to manage the inventory.
Create a main loop to interact with the user.
The loop should prompt the user to choose from various options such as adding, updating,
viewing, removing items, or searching by category."""

# start inventory
inventory = []

def add_item():

    name = input("Name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))
    category = input("Category: ")
# define dictionaries

    item = {"name": name, "price": price, "quantity": quantity, "category": category}
# add  new dictionary to list
    inventory.append(item)

def update_item():
    # get item to be updated
    item_to_update = input("Item to update: ")
    # update item in dictionary

    for item in inventory:
        if item_to_update == item["name"]:
            item["price"] = float(input("New Price: "))
            item["quantity"] = int(input("New Quantity: "))
            item["category"] = input("New Category: ")
            print(f"{item_to_update} has been updated!")
            break
    else:
        print(f"No item named '{item_to_update}' found in inventory.")




def view_inventory():


        if not inventory:
            print("Inventory is empty.")
            return
        for item in inventory:
            print(
                f"Name: {item['name']}, Price: {item['price']}, Quantity: {item['quantity']}, Category: {item['category']}")




def remove_item():
    name = input("Name of Item to remove: ")
    for item in inventory:
        if item["name"] == name:
            inventory.remove(item)
            print(f"{name} has been removed.")

            break

    else:
        print(f"No item named '{name}' found in inventory.")



def search_by_category():
    category = input("Enter category to search for: ")
    results = [item for item in inventory if item["category"] == category]

    if results == []:
        print(f"No category named '{category}' found in inventory.")

    else:
        for item in results:
            print(
                f"Name: {item['name']}, Price: {item['price']}, Quantity: {item['quantity']}, Category: {item['category']}")


def main():
    while True:
        print("\n===== Market Inventory Menu =====")
        print("1. Add Item")
        print("2. Update Item")
        print("3. View Inventory")
        print("4. Remove Item")
        print("5. Search by Category")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == '1':
            add_item()
        elif choice == '2':
            update_item()
        elif choice == '3':
            view_inventory()
        elif choice == '4':
            remove_item()
        elif choice == '5':
            search_by_category()
        elif choice == '6':
            print("Exiting program...")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")
# run program using main function
main()
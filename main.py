"""
Inventory Management System

A simple CLI tool for managing inventory.

Features:
- Add, delete, search items
- Export to CSV
- Low stock alerts

Data stored in: inventory.json
"""

import json
import os
import csv

FILE = "inventory.json"


# Load inventory from file
def load_inventory():
    if not os.path.exists(FILE):
        return {}

    with open(FILE, "r") as f:
        return json.load(f)


# Save inventory to file
def save_inventory(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# Add item
def add_item(inventory):
    name = input("Item name: ")
    qty = int(input("Quantity: "))

    if name in inventory:
        inventory[name] += qty
    else:
        inventory[name] = qty

    print(f"{name} added/updated successfully!")


# View inventory
def view_inventory(inventory):
    if not inventory:
        print("Inventory is empty.")
        return

    print("\n--- INVENTORY ---")
    for item, qty in inventory.items():
        print(f"{item}: {qty}")


# Delete item from inventory
def delete_item(inventory):
    name= input("enter Item to delete: ")
    if name in inventory:
        del inventory[name]
        print(f"{name} deleted successfully!")
    else:
        print("Item not found.")

#  Search items in inventory
def search_item(inventory):
    name= input("Enter item to search: ")
    if name in inventory:
        print(f"{name}: {inventory[name]}")
    else:
        print("Item not found") 
# Checks if stock is low
def check_low_stock(inventory):
    print("\n---  LOW STOCK ITEMS (<=3) ---")          
    found= False
    for item, qty, in inventory.items():
        if qty <= 3:
            print(f"{item}:n{qty}")
            found= True
    if not found:
        print("No low stock items")        

# 
def export_to_csv(inventory):
    with open("inventory.csv", "w", newline="") as f:
        writer = csv.writer(f)

        writer.writerow(["Item", "Quantity"])

        for item, qty in inventory.items():
            writer.writerow([item, qty])

    print("Exported to inventory.csv")        


# Main menu
def main():
    inventory = load_inventory()

    while True:
        print("\n1. Add Item")
        print("2. View Inventory")
        print("3. Delete Item")
        print("4. Search Item")
        print("5. Export to csv")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            add_item(inventory)
            save_inventory(inventory)

        elif choice == "2":
            view_inventory(inventory)
            check_low_stock(inventory)

        elif choice == "3":
            delete_item(inventory)  
            save_inventory(inventory)  

        elif choice == "4":
            search_item(inventory)    
            
        elif choice == "5":   
            export_to_csv(inventory) 


        elif choice == "6":
            save_inventory(inventory)
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
# Supplier Order Management Entry System

# Database
orders = [
    {
        "order_id": 1,
        "supplier_name": "PT. Jayamart Sumber Makmur",
        "item": "Steel Bar Plate",
        "quantity": 34,
        "unit": "bar",
        "status": "Pending"
    },
    {
        "order_id": 2,
        "supplier_name": "PT. Future Star International Trade",
        "item": "Iron Rod Steel",
        "quantity": 34,
        "unit": "pcs",
        "status": "Delivered"
    },
    {
        "order_id": 3,
        "supplier_name": "PT. Lintas Cahaya Alam",
        "item": "Bio Solar(B40)",
        "quantity": 1500000,
        "unit": "liter",
        "status": "Initiation"
    }
]

# Menu
def show_menu():
    print("\n=== Supplier Order Management Entry ===")
    print("1. Create Order")
    print("2. Read Orders")
    print("3. Update Order")
    print("4. Delete Order")
    print("5. Exit")

# Untuk Pembuatan
def create_order():
    order_id = orders[-1]["order_id"] + 1 if orders else 1
    supplier_name = input("Supplier Name: ")
    item = input("Item Name: ")
    quantity = int(input("Quantity: "))
    unit = input("Unit: ")
    status = input("Status (Initiation/Pending/Delivered): ")

    orders.append({
        "order_id": order_id,
        "supplier_name": supplier_name,
        "item": item,
        "quantity": quantity,
        "unit": unit,
        "status": status
    })

    print("✅ Order created successfully.")

# Untuk Pembacaan
def read_orders():
    if not orders:
        print("❌ No orders found.")
        return

    print("\n--- Supplier Orders ---")
    for o in orders:
        print(f"ID: {o['order_id']} | Supplier: {o['supplier_name']} | "
              f"Item: {o['item']} | Qty: {o['quantity']} | Unit:{o['unit']} | Status: {o['status']}")

# Untuk Update
def update_order():
    order_id = int(input("Enter Order ID to update: "))

    for o in orders:
        if o["order_id"] == order_id:
            o["supplier_name"] = input("New Supplier Name: ")
            o["item"] = input("New Item Name: ")
            o["quantity"] = int(input("New Quantity: "))
            o["unit"] = input("unit: ")
            o["status"] = input("New Status: ")
            print("✅ Order updated successfully.")
            return

    print("❌ Order ID not found.")

# Untuk Penghapusan
def delete_order():
    order_id = int(input("Enter Order ID to delete: "))

    for o in orders:
        if o["order_id"] == order_id:
            orders.remove(o)
            print("✅ Order deleted successfully.")
            return

    print("❌ Order ID not found.")

# Main Program Loop
while True:
    show_menu()
    choice = input("Choose menu (1-5): ")

    if choice == "1":
        create_order()
    elif choice == "2":
        read_orders()
    elif choice == "3":
        update_order()
    elif choice == "4":
        delete_order()
    elif choice == "5":
        print("👋 Exiting program...")
        break
    else:
        print("❌ Invalid choice. Please select 1-5.")

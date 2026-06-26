# Changed from [] to {}
items: dict[int, dict] = {} 

def add_item(name: str,
             description: str,
             price: int | float,
             quantity: int) -> bool:
    
    if price<1 or quantity<1:
        return False
    
    # Generate ID based on current dictionary size
    unique_id = len(items) + 1
    
    # Instead of .append(), we assign to a KEY
    items[unique_id] = {
        "name": name,
        "description": description,
        "price": price,
        "quantity": quantity
    }
    
    return True

def del_item(item_id)->bool:
    if item_id in items:
        del items[item_id]
        return True
    else:
        print(f"Error:item{item_id} not found")
        return False
    # Our data is now a dictionary: {id: {details}}
items: dict[int, dict] = {}

def update_item_dict(
        item_id: int,
        name: str,
        description: str,
        price: int | float,
        quantity: int) -> bool:
    
    # 1. Validation (Same as before)
    if price < 1 or quantity < 1:
        return False

    # 2. The "Existence" Check
    # Instead of find_item(id), we just check if the ID is a KEY in our dict
    if item_id not in items:
        print(f"Error: Item ID {item_id} does not exist!")
        return False

    # 3. The Update
    # Direct access! No index, no mapping, no loop.
    items[item_id] = {
        "name": name,
        "description": description,
        "price": price,
        "quantity": quantity
    }
    
    return True
# items = {101: {"name": "Phone", "quantity": 10}, 102: {"name": "Laptop", "quantity": 5}}

def update_stock(item_id: int, quantity: int):
    # 1. Check if the ID exists in the dictionary keys
    if item_id in items:
        # 2. Check if we have enough stock
        if items[item_id]['quantity'] >= quantity:
            # 3. Subtract directly from that specific ID
            items[item_id]['quantity'] -= quantity
            print(f"Stock updated. New quantity: {items[item_id]['quantity']}")
        else:
            print("Error: Not enough stock!")
    else:
        print("Error: Item ID not found.")

        # items = {1: {"name": "Laptop", ...}, 2: {"name": "Phone", ...}}

def search_item_by_name(name: str) -> list[dict]:
    results = []
    
    # .values() gives you just the dictionaries (ignoring the IDs/Keys)
    for item in items.values():
        if name.lower() in item['name'].lower():
            results.append(item)
            
    return results
# items = {1: {"name": "Pen", "price": 10, "quantity": 100}, ...}

def print_inventery_menu():
    print("id\tname\tprice\tquantity")
    # item_id is the Key, details is the Dictionary value
    for item_id, details in items.items():
        print(f"{item_id}\t{details['name']}\t{details['price']}\t{details['quantity']}")

def print_sales_menu():
    """This method prints items for customers (hiding quantity)"""
    print("id\tname\tprice")
    for item_id, details in items.items():
        print(f"{item_id}\t{details['name']}\t{details['price']}")
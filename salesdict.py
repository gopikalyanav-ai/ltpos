# items = {1: {"name": "Laptop", "quantity": 5}, ...}
from inventeryindict import items,update_stock
CART:dict={}
def add_item_to_cart(item_id: int, quantity: int) -> None:
    # Step 1: Check if it exists and grab it at the same time
    # .get() returns the item if it exists, or None if it doesn't
    item = items.get(item_id)
    
    if item is None:
        print("Invalid item")
        return
        
    # Step 2: Check stock
    if quantity > item['quantity']:
        print("Not enough stock")
        return
        
    # Step 3: Add to cart
    CART[item_id] = quantity

def remove_item_from_cart(item_id:int)->bool:
    if item_id in CART:
        del CART[item_id] 
        return True
    return False  
def generate_bill() -> int | float:
    total_amount = 0
    print("\n--- FINAL BILL ---")
    for item_id, quantity in CART.items():
        item = items.get(item_id)
        if item:
            line_total = item['price'] * quantity
            total_amount += line_total
            print(f"{item['name']}\t x{quantity}\t ${line_total}")
            
    print(f"------------------")
    print(f"TOTAL: \t\t ${total_amount}")
    return total_amount
def finish_transaction():
    for item_id, quantity in CART.items():
        update_stock(item_id, quantity)
    CART.clear()    

def print_cart_items():
    if not CART:
        print("Cart is empty")
        return

    print("items in cart")
    print(f"id\tquantity\t")
    for item_id, quantity in CART.items():
        print(f"{item_id}\t{quantity}")
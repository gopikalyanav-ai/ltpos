ITEMS: list[dict] = []


def add_item(
        name: str,
        description: str,
        price: int | float,
        quantity: int) -> bool:
    
     if price < 1 and quantity < 1:
        return False

     unique_id = len(ITEMS) + 1
     ITEMS.append({
        "id": unique_id,
        "name": name,
        "description": description,
        "price": price,
        "quantity": quantity
     })
     return True

def find_item(item_id:int) -> int|None:

     index = None
    for id, item in enumerate(ITEMS):
        if item['id'] == item_id:
            index = id
            break
    return index
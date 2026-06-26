"""This module will have necessary functions to handle Inventory
"""
#items:list[[str,object]]=[]
items:list[dict]=[]
def add_item(name:str,
             description:str,
             price:int|float,
             quantity:int) ->bool:
    """Add items to inventory

    Args:
        Name (str): Name of item
        Description (str): item description
        price (int | float):Price of item
        quantity (int): quantity of item

    Returns:
        bool: Returns true if item is added otherwise Returns false

    """
     # validate
    # Todo: As of now we are sending only True or False but not the reason
    #       when values are invalid. This needs to be fixed
    if price < 1 or quantity < 1:
        return False

    unique_id=len(items)+1
    items.append({
        "id":unique_id,
        "name":name,
        "description":description,
        "price":price,
        "quantity":quantity

    })
    return True
 
def find_item(item_id:int)->int|None:
    index=None
    for id, item in enumerate(items):
        if item['id'] == item_id:
            index = id
            break
    return index


def update_item(
        item_id:int,
        name: str,
        description: str,
        price: int | float,
        quantity: int) -> bool:
    if price < 1 or quantity < 1:
        return False
    index = find_item(item_id) # here comparidsion kadu ikkada index place lo find_item(item_id) vunda
    if index == None:
        return False
        
    items[index] = {
        "id": item_id,
        "name": name,
        "description": description,
        "price": price,
        "quantity": quantity
    }
    return True    

def get_item(item_id:int)->dict|None:
    index=find_item(item_id)
    if index==None:
        return None
    return items[index]
def update_stock(item_id: int, quantity: int):
    index = find_item(item_id)
    if index is not None:
        if items[index]['quantity'] >= quantity:
            items[index]['quantity'] -= quantity


def delete_item(item_id:int)->bool: 
    index=find_item(item_id) 
    if index==None:
        return False
    del items[index]
    return True
def search_item_by_name(name: str) -> list[dict]: 
       """This method is used to search items by name   
         Args:        name (str): name of the product    
         Returns:        list[dict] | None: items found    """   
       results = []   
       for item in items:       
         if name.lower() in item['name'].lower():            
            results.append(item)   
       return results
def print_inventery_menu():
         print("id\tname\tprice\tquantity")  
         for item in items:
            print(f"{item['id']}\t{item['name']}\t{item['price']}\t{item['quantity']}")
def print_sales_menu():    
    """This method will print all the items with its item id and item details    """   
    print("id\tname\tprice")    
    for item in items:       
        print(f"{item['id']}\t{item['name']}\t{item['price']}")

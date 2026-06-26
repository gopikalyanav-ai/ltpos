
from Inventory import(print_sales_menu,
                      print_inventery_menu,
                      add_item,
                      delete_item,
                      find_item,
                      get_item,
                      update_item,
                      search_item_by_name,
                      update_stock
                      )
from sales import(add_item_to_cart,
                  remove_item_from_cart,
                  generate_bill,
                  finish_transaction,
                  print_cart_items     
                  )
def innventery_menu()->None:
     while True:
          print_inventery_menu()
          item_id=int(input("enter item_id: "))
          name=input("enter product name: ")
          description=input("Describe about item")
          price=int(input("enter price: "))
          quantity=int(input("enter quantity: "))
          add_item(name,description,price,quantity)
          choice = input("Do you want to continue adding items. Enter Y for yes and N for no: ")
          if choice.lower() == 'n':
            print_inventery_menu()
            break

def sales_menu()->None:
     while True:
          print("items available in inventery")
          print_inventery_menu()
          item_id=int(input("enter item_id: "))
          quantity=int(input("enter quantity: "))
          add_item_to_cart(item_id,quantity)
          choice=input("enter your choice if you want to continue press Y other wise press N:")
          print_sales_menu()
          if choice.lower()=='n':
               print_cart_items()
               total_bill=generate_bill()
               print(f"total bill is: {total_bill}")
               print_inventery_menu()

               #input("enter to confirm payment. ")
               finish_transaction()
               break
                


   
"""
This module is an entry point for tht lt_pos Application

"""
def main_menu():
     '''
     this function will Display menu
     return: none

     '''
     while True:
            print("====Ltpos===",end="\n\n")
            print("1.sale")
            print("2.Inventory")
            print("3.Exit")
            option=input("select option: ")
            if option.isnumeric():
                if option=="1":
                    print("you have selected sale")
                    sales_menu()
                elif option=="2":
                    print("you have selected Inventory")
                    innventery_menu()
                elif option=="3":
                    print("Good bye")
                    break
                else:
                     print("invalid option")
            else:
                print("invalid option")    




if __name__=="__main__":

     
    main_menu()
                  
import vending_machine

def main():
    vending_machine.load_data()
    
    while True:
        vending_machine.display_menu(vending_machine.current_balance)
        print("Options: [1] Insert Money | [2] Buy Item | [3] Exit")
        choice = input("What would you like to do? ")

        if choice == "1":
            vending_machine.current_balance = vending_machine.insert_money(vending_machine.current_balance)
        elif choice == "2":
            vending_machine.current_balance = vending_machine.purchase_item(vending_machine.current_balance)
        elif choice == "3":
            if vending_machine.current_balance > 0:
                print("Returning change: $" + vending_machine.format_price(vending_machine.current_balance))
            print("thanks for using my code goodbye!")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
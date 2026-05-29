import os

DEFAULT_INVENTORY = {
    "A1": {"name": "Cola", "price": 1.5, "stock": 5},
    "A2": {"name": "Sparkling Water", "price": 1.25, "stock": 8},
    "A3": {"name": "Iced Coffee", "price": 2.5, "stock": 3},
    "A4": {"name": "Green Tea", "price": 1.75, "stock": 6},
    "B1": {"name": "Potato Chips", "price": 1.0, "stock": 10},
    "B2": {"name": "Pretzels", "price": 1.25, "stock": 7},
    "B3": {"name": "Popcorn", "price": 1.5, "stock": 4},
    "B4": {"name": "Beef Jerky", "price": 3.0, "stock": 5},
    "C1": {"name": "Chocolate Bar", "price": 1.2, "stock": 12},
    "C2": {"name": "Gummy Bears", "price": 1.1, "stock": 9},
    "C3": {"name": "Granola Bar", "price": 0.85, "stock": 1},
    "C4": {"name": "Mint Gum", "price": 0.5, "stock": 15},
}

FILE_NAME = "inventory.txt"
inventory = {}
current_balance = 0.0

def format_price(amount):
    str_amount = str(amount)
    if "." not in str_amount:
        return str_amount + "." + "0" + "0"
    
    parts = str_amount.split(".")
    integer_part = parts[0]
    decimal_part = parts[1]
    
    if len(decimal_part) == 1:
        decimal_part += "0"
    elif len(decimal_part) > 2:
        decimal_part = decimal_part[:2]
        
    return integer_part + "." + decimal_part

def load_data():
    global inventory, current_balance
    if os.path.exists(FILE_NAME):
        loaded_inventory = {}
        with open(FILE_NAME, "r") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                # Check if this line holds our persistent balance tracker
                if line.startswith("BALANCE|"):
                    _, bal_val = line.split("|")
                    current_balance = float(bal_val)
                    continue
                    
                code, name, price, stock = line.split("|")
                loaded_inventory[code] = {
                    "name": name,
                    "price": float(price),
                    "stock": int(stock)
                }
        inventory = loaded_inventory
    else:
        inventory = DEFAULT_INVENTORY.copy()
        current_balance = 0.0
        save_data()

def save_data():
    with open(FILE_NAME, "w") as f:
        for code, item in inventory.items():
            line = f"{code}|{item['name']}|{item['price']}|{item['stock']}\n"
            f.write(line)
        # Write the wallet balance as the final line in the storage registry
        f.write(f"BALANCE|{current_balance}\n")

def display_menu(balance):
    print("\n=============================================")
    print("             Bench's Vending Machine")
    print("=============================================")
    
    categories = {"A": "DRINKS", "B": "SNACKS", "C": "SWEETS"}
    current_cat = ""

    for code in inventory:
        item = inventory[code]
        if code[0] != current_cat:
            current_cat = code[0]
            print("\n--- " + categories[current_cat] + " ---")
        
        if item['stock'] > 0:
            status = "$" + format_price(item['price'])
        else:
            status = "OUT OF STOCK"
            
        print("[" + code + "] " + item['name'] + " | " + status + " (" + str(item['stock']) + " left)")
    
    print("---------------------------------------------")
    print("Current Balance: $" + format_price(balance))
    print("---------------------------------------------")

def insert_money(balance):
    global current_balance
    amount_str = input("Insert money (amount: 10, 20, 30, 40, 50...): ").strip()
    is_valid_numeric = amount_str.replace('.', '', 1).isdigit()
    
    if is_valid_numeric:
        amount = float(amount_str)
        if amount > 0:
            current_balance = balance + amount
            save_data()  # Save instantly when money goes in
            return current_balance
        else:
            print("Invalid amount.")
            return balance
    else:
        print("Please enter a valid number.")
        return balance

def purchase_item(balance):
    global current_balance
    code = input("Enter the code of the item you want: ").upper()
    
    if code not in inventory:
        print(" Invalid code.")
        return balance

    item = inventory[code]
    
    if item['stock'] <= 0:
        print(" Sorry, " + item['name'] + " is sold out.")
    elif balance < item['price']:
        needed = item['price'] - balance
        print(" Insufficient funds. You need $" + format_price(needed) + " more.")
    else:
        current_balance = balance - item['price']
        item['stock'] = item['stock'] - 1
        print(f"\n {item['name']} dispensed!") 
        
        save_data()  # Save balance changes along with inventory changes
        
        print("Remaining Balance: $" + format_price(current_balance))
        print("Thank you!")
    
    return current_balance
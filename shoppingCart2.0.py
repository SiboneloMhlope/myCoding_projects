names  = ["Nike", "Puma", "Vans", "Adidas", "Mike"]
prices = [999.99, 799.99, 899.99, 1289.99, 299.99]
 
registered_usernames = []
registered_passwords = []
 
 

def account_menu():
    while True:
        print("1 - Create Account")
        print("2 - Log In")
        print("3 - Exit")
 
        choice = input("Enter choice: ")
 
        if choice == "1":
            create_account()
 
        elif choice == "2":
            user = login()
            if user != None:
                return user
 
        elif choice == "3":
            print("Goodbye")
            return None
 
        else:
            print("Invalid option. Please enter 1, 2 or 3.")
 
 

def create_account():
    while True:
        username = input("Enter a username: ")
 
        if username == "":
            print("Error: Username cannot be empty")
 
        elif username[0].isdigit() or not username[0].isalpha():
            print("Error: Invalid character. The first letter must be a capital letter")
 
        elif username[0].islower():
            print("Error: The first letter of your username must be a capital letter (e.g. John, Bob)")
 
        elif username in registered_usernames:
            print("Error: That username is already taken. Please choose another")
 
        else:
            print("Username accepted!")
            break
 
   
    while True:
        password = input("Enter a password: ")
 
        has_upper   = False
        has_lower   = False
        has_digit   = False
        has_special = False
 
        special_characters = "!@#$%^&*-_=+?/\|~`'"
 
        for letter in password:
            if letter.isupper():
                has_upper = True
            if letter.islower():
                has_lower = True
            if letter.isdigit():
                has_digit = True
            if letter in special_characters:
                has_special = True
 
        if has_upper == False:
            print("Error: Password must have at least one capital letter (e.g. A, B, C)")
 
        elif has_lower == False:
            print("Error: Password must have at least one small letter (e.g. a, b, c)")
 
        elif has_digit == False:
            print("Error: Password must have at least one number (e.g. 1, 2, 3)")
 
        elif has_special == False:
            print("Error: Password must have at least one special character (e.g. ! @ # $ %)")
 
        else:
            print("Password accepted!")
            break
 
    registered_usernames.append(username)
    registered_passwords.append(password)
    print("Account created! You can now log in")
 
def login():
    print("Log In")
 
    attempts = 3
 
    while attempts > 0:
        username = input("Username: ")
        password = input("Password: ")
 
        found = False
 
        for i in range(len(registered_usernames)):
            if registered_usernames[i] == username and registered_passwords[i] == password:
                found = True
                break
 
        if found == True:
            print("Login successful! Welcome, " + username)
            return username
        else:
            attempts = attempts - 1
            if attempts > 0:
                print("Error: Wrong username or password. " + str(attempts) + " attempt(s) left")
            else:
                print("Error: Too many failed attempts. Going back to main menu")
                return None
            
 
def search_cart(search, cart_items, cart_quantities):
    search = search.lower()
    found = False
 
    print("Search results for '" + search)
 
    for i in range(len(cart_items)):
        item_name = cart_items[i].lower()
 
        if item_name.startswith(search) or search in item_name:
            print("  " + cart_items[i] + " x" + str(cart_quantities[i]))
            found = True
 
    if found == False:
        print("  No items in your cart match '" + search)
 
def shopping_cart(username):
    cart_items      = []
    cart_quantities = []
 
    print("Logged in as: " + username)
 
    while True:
        for i in range(len(names)):
            print(str(i + 1) + ". " + names[i] + " - R" + str(prices[i]))
 
        print("A - Add item")
        print("R - Remove item")
        print("S - Search cart")
        print("D - Chechout")
        print("L - Log out")
 
        choice = input("Enter choice: ")
 
        if choice == "A":
            item_number = input("Enter item number to add: ")
 
            if item_number.isdigit() == False:
                print("Error: Please enter a valid number")
 
            else:
                item_number = int(item_number)
 
                if item_number < 1 or item_number > len(names):
                    print("Error: Please enter a number between 1 and " + str(len(names)))
 
                else:
                    qty = input("How many do you want?: ")
 
                    if qty.isdigit() == False or int(qty) < 1:
                        print("Error: Please enter a valid quantity (1 or more)")
 
                    else:
                        qty = int(qty)
                        cart_items.append(names[item_number - 1])
                        cart_quantities.append(qty)
                        print(names[item_number - 1] + " x" + str(qty) + " added to cart!")
 
        elif choice == "R":
            if len(cart_items) == 0:
                print("Your cart is empty. Nothing to remove")
 
            else:
                print("Your cart: " + str(cart_items))
                remove_item = input("Enter item name to remove: ")
 
                if remove_item in cart_items:
                    index = cart_items.index(remove_item)
                    cart_items.remove(remove_item)
                    cart_quantities.pop(index)
                    print(remove_item + " removed")
                else:
                    print("That item is not in your cart")
 
        elif choice == "S":
            if len(cart_items) == 0:
                print("Your cart is empty. Add items first before searching")
 
            else:
                query = input("Search cart for: ")
                search_cart(query, cart_items, cart_quantities)
 
        elif choice == "D":
            if len(cart_items) == 0:
                print("Your cart is empty. Add items before checking out")
 
            else:
                total = 0
 
                for i in range(len(cart_items)):
                    for j in range(len(names)):
                        if cart_items[i] == names[j]:
                            item_total = prices[j] * cart_quantities[i]
                            total = total + item_total
                            print(cart_items[i] + " x" + str(cart_quantities[i]) + " = R" + str(item_total))
 
                print("Total: R" + str(total))
                print("Thank you for shopping, " + username)
                break
 
        elif choice == "L":
            print("Logged out. Goodbye, " + username)
            break
 
        else:
            print("Invalid option. Please choose A, R, S, D or L")
 
while True:
    user = account_menu()
 
    if user == None:
        break
 
    shopping_cart(user)


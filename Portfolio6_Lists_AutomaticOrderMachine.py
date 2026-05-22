##Read Me: In fulfillment for the subject BES 10a,this project is a Python-based Automatic Order Machine that allows users to select items from arestaurant menu and generates a categorized receipt with a calculated total. It demonstrates basic programming concepts such as user input and print functions for interaction, alongside type conversion (float()) for mathematical data processing. The code features list creation and concatenation to organize menu categories, definite (for) and indefinite (while) loops to handle continuous user ordering, and string parsing methods like .split() and .startswith() to accurately extract prices and calculate the final bill using the built-in sum() function.

#The menu information was taken from Template.Net
#source link: https://www.template.net/edit-online/390504/restaurant-food-menu-template

#A list containing every item on our menu and its price.
full_menu = [
    "Mozzarella Sticks - $7.99",
    "Stuffed Mushrooms - $8.99",
    "Chicken Tenders - $9.99",
    "Bruschetta - $6.99",
    "Loaded Potato Skins - $8.99",
    "Caesar Salad - $10.99",
    "Greek Salad - $11.99",
    "Chicken Tortilla Soup - $7.99",
    "Clam Chowder - $8.99",
    "House Salad - $8.99",
    "Grilled Salmon - $18.99",
    "Chicken Parmesan - $16.99",
    "Beef Stroganoff - $17.99",
    "Vegetable Stir-Fry - $14.99",
    "Ribeye Steak - $24.99",
    "Iced Tea - $2.99",
    "Lemonade - $2.99",
    "Soda - $2.49",
    "Coffee - $2.49",
    "Milkshakes - $4.99"
]

##This is the title section##
print("-----------------------------------------------------------------------------")
print("                         A PLACE FOR EVERY TASTE")
print("                 Welcome to our Automatic Order Machine!")
print("Here is our full menu:")
print("-----------------------------------------------------------------------------")
##For any section in the page containing "print ('')", expect it to be a page break/space##
print ('')        


# Go through the menu list one by one and display each item on the screen.
for item in full_menu:
    print(item)

print("")
print("-----------------------------------------------------------------------------")
print("Type the name of the item you want to order (e.g., 'Soda' or 'Ribeye Steak').")
print("Type 'done' when you are finished.")
print ("")

# Create empty lists to keep track of the items the customer orders and their exact prices.
ordered_items = list()
item_prices = list()

# Keep asking the user for their order over and over until they type 'done'.
while True:
    entry = input('Enter item name (or "done"): ')
    
    # If the user types 'done', we stop asking and move on to the receipt.
    if entry == 'done':
        break
        
    # We use a simple true/false tracker to see if the user's input matches anything.
    item_found = False
    
    # Check the user's input against every single item on the menu.
    for menu_item in full_menu:
        
        # If the menu item starts with the exact letters the user typed, we consider it a match.
        if menu_item.startswith(entry):
            
            # Add the matched menu text to the customer's order list.
            ordered_items.append(menu_item)
            
            # Cut the menu text at the dollar sign '$' to separate the item name from the price.
            pieces = menu_item.split('$')
            
            # Turn the price text (the second piece) into a decimal number.
            price_number = float(pieces[1])
            
            # Save that number in our prices list so we can add it up later.
            item_prices.append(price_number)
            
            print("Successfully added to your order!")
            print("")
            
            # Update our tracker to show we successfully found the item.
            item_found = True
            
            # Stop searching the menu since we already found what the user wanted.
            break 
            
    # If we checked the whole menu and our tracker still says false, tell the user.
    if item_found == False:
        print("Sorry, we couldn't find that exact item. Please check your spelling.")
        print ("")

print("----------------------------- YOUR RECEIPT ----------------------------------")

# Print out everything the user successfully ordered.
for item in ordered_items:
    print(item)

print("-----------------------------------------------------------------------------")

# Automatically add up all the numbers we saved in our prices list to get the final bill.
total_cost = sum(item_prices)
print("Total Amount: $" + str(total_cost))
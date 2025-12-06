"""
Author: Ukpono Ekong

Ask the user for a list of list of items in a shopping list, stop asking for items when the user types "quit."

Then complete the following:

1. Loop through the items in the regular way (for example, for thing in the_list) and display each one to make sure you have the initial list built correctly.

2. Add another loop to go through and print the items in the list, but this time, instead of using the for ... in syntax, use an index (for example, for ... in range) and then access the item using the index and the square brackets. Print the index in front of the items like so: 0. Milk

3. Ask the user for an index and a new shopping list item. Replace the item at that index with the new item. Then, display the whole list again.
"""

shopping_list = []

user_list = ""

print("\nPlease enter the items of the shopping list (type: quit to finish):")

#while loop to keep loopng till user input is equal to quit.
while user_list != "quit":

    user_list = str(input("Enter your item: ")).lower()
    if user_list != "quit":
        shopping_list.append(user_list) #Add user input to the empty list

print("\nThe shopping list is:")
for item in shopping_list: #loop through toget each item on the list
    print(item)       

print("\nThe shopping list with indexes is:")
for i in range(len(shopping_list)): #loop to get item indexes on the list
    item = shopping_list[i]
    print(f"{i} - {item}")

#get user index to remove an item
new_item_index = int(input("\nWhich item would you like to change? "))

#add item to the list.
new_item = input("What is the new item? ").lower()

shopping_list.pop(new_item_index) #in-bult function to remove item at the user inputed index
shopping_list.insert(new_item_index, new_item) #to insert item at user position and the item

print("\nThe new shopping list with indexes is:")
for i in range(len(shopping_list)):
    item = shopping_list[i]
    print(f"{i} - {item}") #print at the index and item, side-by-side

print()
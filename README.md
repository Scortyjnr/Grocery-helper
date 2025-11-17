#  Grocery-helpe
## Python Exercise: Grocery Shopping List Manager

### Objective:
Create a Python program that allows the user to manage a grocery shopping list. The user can add items, remove items, and view the list. The program will use a **list** to store the grocery items, and the user can interact with it using a simple menu.

---

### Instructions:

1. **Start with an empty grocery list** (using a list).
2. **Ask the user** what they want to do:
   - Add an item
   - Remove an item
   - View the current list
   - Exit the program
3. Use a **loop** to keep asking the user until they choose to exit.
4. Implement the following functionality:
   - If the user chooses to add an item, ask for the item name and add it to the list.
   - If they want to remove an item, ask for the item name and remove it (if it exists).
   - If they want to view the list, display all the items in the grocery list.
   - If they choose to exit, stop the program.

### Example Output:
```commandline
What would you like to do?
1. Add item
2. Remove item
3. View list
4. Exit
Enter your choice: 1
Enter the item to add: Apples

What would you like to do?
1. Add item
2. Remove item
3. View list
4. Exit
Enter your choice: 3
Current grocery list: ['Apples']

What would you like to do?
1. Add item
2. Remove item
3. View list
4. Exit
Enter your choice: 4
Goodbye!
```

### Concepts Covered:

* **Lists**: To store grocery items.
* **For loops**: Looping through the list to display items.
* **If-else statements**: To check the user’s choice.
* **Input/output**: Interacting with the user.
* **Basic list methods**: .append() to add items and .remove() to remove them.

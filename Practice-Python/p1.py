# numbers_list = []

# while True:
#     user_input = input("Enter numbers: ")
#     if user_input == "done":
#         break
#     try:
#         number = float(user_input)
#     except ValueError:
#         print("only numbers are allowed!")
#         continue
#     numbers_list.append(number)

# def calculation(numbers_list):
#     total_sum = 0
#     even_count = 0
#     odd_count = 0
#     largest = numbers_list[0]
#     smallest = numbers_list[0]

#     for i in numbers_list:
#         total_sum += i

#         if i % 2 == 0:
#             even_count += 1
#         else:
#             odd_count += 1

#         if i > largest:
#             largest = i

#         if i < smallest:
#             smallest = i

#     return{
#         "total": total_sum,
#         "even": even_count,
#         "odd": odd_count,
#         "large": largest,
#         "small": smallest
#          }
# if numbers_list:
#     results = calculation(numbers_list)
#     print(f"Sum of total Numbers: {results['total']}")
#     print(f"Largest number: {results['large']}")
#     print(f"Smallest number: {results['small']}")
#     print(f"Even number count: {results['even']}")
#     print(f"Odd numbers count: {results['odd']}")
# else:
#     print("The number list is empty!!")




# num_list = []

# while True:
#     user_input = input("Enter positive integer: ")
#     if user_input == "done":
#         break
#     try:
#         number = int(user_input)
#     except ValueError:
#         print("Only numbers are allowed.")
#         continue

#     if number <= 0:
#         print("Only positive integers greater than 0 are allowed.")
#         continue
    
#     num_list.append(number)

# def cal(num_list):
#     total_sum = 0
#     largest = num_list[0]
#     smallest = num_list[0]
#     greaterThanAvg = 0

#     for i in num_list:
#         total_sum += i

#         if i > largest:
#             largest = i
#         if i < smallest:
#             smallest = i
#         num_length = len(num_list)
#         average = total_sum / num_length
#     for i in num_list:
#         if i > average:
#             greaterThanAvg += 1

#     return total_sum, largest, smallest, greaterThanAvg

# if num_list:
#     totol, large, small, thanAvg = cal(num_list)
#     print(f"Total: {totol}")
#     print(f"Largest: {large}")
#     print(f"Smallest: {small}")
#     print(f"Greater than average: {thanAvg}")
# else:
#     print("list is empty!!")




# def check_password_strength():
#     valid_count = 0
#     invalid_count = 0
    
#     while True:
#         user_input = input("Enter a password: ")
        
#         if user_input == "done":
#             break
            
#         if len(user_input) >= 8:
#             has_good_length = True
#         else:
#             has_good_length = False
            
#         has_digit = False
#         has_uppercase = False
        
#         for char in user_input:
#             if char.isdigit():
#                 has_digit = True
#             if char.isupper():
#                 has_uppercase = True
                
#         if has_good_length and has_digit and has_uppercase:
#             print("Valid password!")
#             valid_count = valid_count + 1
#         else:
#             print("Invalid password!")
#             invalid_count = invalid_count + 1
            
#     return valid_count, invalid_count

# total_valid, total_invalid = check_password_strength()

# print("--- Final Summary Results ---")
# print(f"Total Valid Passwords: {total_valid}")
# print(f"Total Invalid Passwords: {total_invalid}")




# Expenses = []

# while True:
#     user_input = input("Enter your expenses: ")
#     if user_input == "done":
#         break
#     try:
#         Expense = int(user_input)
#     except ValueError:
#         print("please enter only numbers!")
#         continue
#     if Expense <= 0:
#         print("don't allow less than 0")
#         continue
#     Expenses.append(Expense)

# def calculation(Expenses):
#     total_expenses = 0
#     highest_expense = Expenses[0]
#     lowest_expense = Expenses[0]
#     greaterThanoneK = 0

#     for num in Expenses:
#         total_expenses += num

#         if num > highest_expense:
#             highest_expense = num
#         if num < lowest_expense:
#             lowest_expense = num

#         if num > 1000:
#             greaterThanoneK += 1

#     average = total_expenses / len(Expenses)

#     return total_expenses, highest_expense, lowest_expense, greaterThanoneK, average

# if Expenses:
#     total, high, low, avg, thanOneK, = calculation(Expenses)
#     print(f"Total expenses: {total}")
#     print(f"Average expenses: {avg:.2f}")
#     print(f"Highest expense: {high}")
#     print(f"Lowest expense: {low}")
#     print(f"Greater than one thousand: {thanOneK}")
# else:
#     print("Expense list is empty!!")




# user = [
#     {"username": "chandar", "class": "BCA", "age": 18},
#     {"username": "alok", "class": "HA", "age": 17},
#     {"username": "dipesh", "class": "BSC", "age": 19}
# ]

# print(user[2]["age"])





# catalog = [
#         {"title": "The art of seduction.", "auther": "robert green"},
#         {"title": "psychology of money.", "auther": "Morgan Housel"}
# ]

# for book in catalog:
#     print(book["title"])




# tasks = [
#     {"title": "wake before 5", "completed": False},
#     {"title": "Do workout", "completed": True}
# ]

# def add_task(title, completed):
#     title = {"title": title, "completed": completed}
#     tasks.append(title)

# def show_taks():
#     for task in tasks:
#         title = task["title"]
#         status = task["completed"]

#         print(f"Title: {title}, completed: {status}")
# add_task("drink 8 glass of water", completed = True)
# show_taks()




# tasks = []
# statuses = []

# while True:
#     choice = input("Choose an option - 1.View tasks, 2.Add task, 3.Exit: ")
    
#     if choice == "1":
#         if len(tasks) == 0:
#             print("\nYour task list is empty!")
#         else:
#             print("\nYour Tasks:")
#             for i in range(len(tasks)):
#                 print(str(i + 1) + ". " + tasks[i] + " [" + statuses[i] + "]")
                
#     elif choice == "2":
#         title = input("Enter task title: ")
#         tasks.append(title)
#         statuses.append("Pending")
#         print("Task added successfully!")
        
#     elif choice == "3":
#         print("Goodbye! Thanks for using the Task Manager.")
#         break
        
#     else:
#         print("Invalid choice. Please type 1, 2, or 3.")





# students = [
#     {"name": "Sita", "marks": 85},
#     {"name": "Ram", "marks": 72},
#     {"name": "Hari", "marks": 55},
#     {"name": "Gita", "marks": 35}
# ]

# def get_grade(marks):
#     if marks >= 80:
#         return "A"
#     elif marks >= 60:
#         return "B"
#     elif marks >= 40:
#         return "C"
#     else:
#         return "Fail"

# for student in students:
#     name = student["name"]
#     marks = student["marks"]
#     grade = get_grade(marks)

# total_marks = 0
# for student in students:
#     total_marks += student["marks"]

# average_marks = total_marks / len(students)

# print(f"Total Marks: {total_marks}")
# print(f"Average Marks: {average_marks:.2f}")

# students.append({"name": "Anita", "marks": 90})
# print(f"\nTotal students now: {len(students)}")




# transactions = [
#     {"type": "deposit", "amount": 500},
#     {"type": "withdraw", "amount": 200},
#     {"type": "withdraw", "amount": 1000},
#     {"type": "deposit", "amount": 300},
# ]

# balance = 1000

# def process(balance, transaction):
#     tx_type = transaction["type"]
#     amount = transaction["amount"]

#     if tx_type == "deposit":
#         balance += amount
#         print(f"Balance after deposit of {amount}: {balance}")
    
#     elif tx_type == "withdraw":
#         if balance >= amount:
#             balance -= amount
#             print(f"Balance after withdrawal of {amount}: {balance}")
#         else:
#             print(f"Insufficient funds for withdrawal of {amount}")
            
#     return balance

# counter = 0
# total_transactions = len(transactions)

# while counter < total_transactions:
#     current_tx = transactions[counter]
#     balance = process(balance, current_tx)
#     counter += 1

# print(f"Transactions processed: {counter}")
# print(f"Final Balance: {balance}")




# inventory = {
#     "apple": {"price": 50, "stock": 10},
#     "milk": {"price": 120, "stock": 3},
#     "bread": {"price": 80, "stock": 0},
# }

# def sell(inventory, item, quantity):
#     if item not in inventory:
#         print(f"Error: {item} is not available in our store.")
#         return 0
    
#     if inventory[item]["stock"] < quantity:
#         print(f"Error: Not enough stock for {item}. Only {inventory[item]['stock']} left.")
#         return 0
    
#     inventory[item]["stock"] -= quantity
#     total_price = inventory[item]["price"] * quantity
#     print(f"Success: Sold {quantity} {item}(s) for {total_price}.")
#     return total_price

# total_revenue = 0

# total_revenue += sell(inventory, "apple", 2)

# total_revenue += sell(inventory, "milk", 5)

# total_revenue += sell(inventory, "bread", 1)

# total_revenue += sell(inventory, "eggs", 12)

# print(f"\nTotal Revenue: {total_revenue}")

# inventory["eggs"] = {"price": 60, "stock": 15}
# print(f"The price of eggs is {inventory['eggs']['price']}.")

# for item, info in inventory.items():
#     if info["stock"] < 5:
#         print(f"Low stock: {item} ({info['stock']} left)")



# def total_by_category(expenses):
#     totals = {}
#     for item in expenses:
#         category = item["category"]
#         amount = item["amount"]
        
#         if amount <= 0:
#             print(f"Skipped invalid expense in {category}: {amount}")
#             continue
            
#         if category in totals:
#             totals[category] += amount
#         else:
#             totals[category] = amount
            
#     return totals

# def biggest_category(totals):
#     if not totals:
#         return None
        
#     biggest = None
#     max_amount = -1
    
#     for category, amount in totals.items():
#         if amount > max_amount:
#             max_amount = amount
#             biggest = category
            
#     return biggest

# expenses = [
#     {"category": "food", "amount": 250},
#     {"category": "transport", "amount": 100},
#     {"category": "food", "amount": 400},
#     {"category": "books", "amount": 800},
#     {"category": "transport", "amount": -50},
#     {"category": "food", "amount": 0},
# ]

# category_totals = total_by_category(expenses)
# top_category = biggest_category(category_totals)
# grand_total = sum(category_totals.values())

# print("\n--- Expense Report ---")
# for category, amount in category_totals.items():
#     print(f"{category}: {amount}")

# print(f"Grand Total: {grand_total}")
# print(f"Biggest Category: {top_category}")


# def add_task(tasks):
#     title = input("Enter task title: ").strip()
#     if title == "":
#         print("Title cannot be empty.")
#     else:
#         tasks.append({"title": title, "done": False})
#         print("Task added.")


# def show_tasks(tasks):
#     if not tasks:
#         print("No tasks yet.")
#         return
#     for number, task in enumerate(tasks, start=1):
#         mark = "x" if task["done"] else " "
#         print(f"{number}. [{mark}] {task['title']}")


# def mark_done(tasks):
#     if not tasks:
#         print("No tasks to mark.")
#         return
#     show_tasks(tasks)
#     choice = input("Task number: ").strip()
#     try:
#         number = int(choice)
#     except ValueError:
#         print("Please enter a valid number.")
#         return
#     if number < 1 or number > len(tasks):
#         print(f"Enter a number between 1 and {len(tasks)}.")
#         return
#     tasks[number - 1]["done"] = True
#     print("Task marked as done.")


# def main():
#     tasks = []
#     while True:
#         print("\n1. Add task")
#         print("2. Show tasks")
#         print("3. Mark task done")
#         print("4. Quit")
#         choice = input("Choose: ").strip()

#         if choice == "1":
#             add_task(tasks)
#         elif choice == "2":
#             show_tasks(tasks)
#         elif choice == "3":
#             mark_done(tasks)
#         elif choice == "4":
#             print("Goodbye!")
#             break
#         else:
#             print("Invalid choice. Please enter 1, 2, 3 or 4.")
# main()





# contacts = {}

# def add_contact(contacts):
#   input_name = input("Enter name: ").strip()
#   input_contact = input("Enter contact: ").strip()

#   if not input_name or not input_contact:
#     print("Error: Name or phone number cannot be empty!")
#   else:
#     contacts[input_name] = input_contact 
#     print(f"Contact for {input_name} added successfully!")

# def show_contacts(contacts):
#   if not contacts:
#     print("Your contact list is empty.")
#   else:
#     for name, number in contacts.items():
#       print(f"{name}: {number}")

# def find_contact(contacts):
#   findThrough = input("Enter name to find number: ").strip()

#   for name in contacts:
#     if name.lower() == findThrough.lower():
#       print(f"{contacts[name]}")
#       return

#   print("Contact not found.")


# while True:
#   print("1. Add Contact")
#   print("2. Show Contacts")
#   print("3. Find Contact")
#   print("4. Quit")

#   choice = input("Choose: ").strip()

#   if choice == "1":
#     add_contact(contacts)
#   elif choice == "2":
#     show_contacts(contacts)
#   elif choice == "3":
#     find_contact(contacts)
#   elif choice == "4":
#     print("Goodbye!")
#     break
#   else:
#     print("Invalid option! Please try again.")





# books = [
#     {"title": "Python Basics", "available": True},
#     {"title": "Web Design", "available": False},
#     {"title": "Data Science", "available": True},
# ]

# def show_books(books):
#     if not books:
#         print("No books in library.")
#         return
        
#     for book in books:
#         status = "Available" if book["available"] else "Borrowed"
#         print(f"{book['title']} - {status}")

# def borrow_book(books, title):
#     for book in books:
#         if book["title"] == title:
#             if not book["available"]:
#                 print("Already borrowed.")
#             else:
#                 book["available"] = False
#                 print(f"you borrowed {title}.")
#                 break
#         else:
#             print("Book not found.")

# show_books(books)
# to_borrow = ["Python Basics", "Web Design", "Cooking", "Python Basics"]
# for i in to_borrow:
#     borrow_book(books, i)
# show_books(books)




# students = [
#     {"name": "chandar", "age": 18, "marks": 78},
#     {"name": "dipesh", "age": 19, "marks": 98}
# ]
# for i in students:
#     print(i["name"])

# students[0]["marks"] = 99

# students[0]["grade"] = "A"

# for i in students:
#     print(students)





# products = [
#     {"name": "shampoo", "price": 89, "stock": 8}
# ]

# user_input = int(input("Enter stock amount: "))

# products[0]["stock"] = user_input

# if products[0]["stock"] == 0:
#     print("out of stock")
# else:
#     print("available")

# for i in products:
#     print(i)




# students = [
#     {"name": "chandar", "marks": 87},
#     {"name": "alok", "marks": 59}
# ]

# for i in students:
#     if i["marks"] >= 80:
#         grade = "Excellent"
#     elif i["marks"] >= 60:
#        grade = "Good"
#     else:
#         grade = "Needs improvement."

#     print(f"{i['name']} - {grade}")




# products = [
#     {"name": "eggs", "price": 99, "stock": 8},
#     {"name": "noodles", "price": 199, "stock": 0},
#     {"name": "salt", "price": 299, "stock": 0}
# ]
# cout_ofs = 0

# for product in products:
#     if product["stock"] == 0:
#         print(f"{product['name']} - Out of stock")
#         cout_ofs += 1
#     else:
#         print(f"{product['name']} - Available")

# print(f"count of out of stock products: {cout_ofs}")




# students = [
#     {"name": "chandar", "marks": 89},
#     {"name": "gaurav", "marks": 99},
#     {"name": "alok", "marks": 90},
#     {"name": "dipesh", "marks": 98}
# ]

# def calculate_average(students):
#     total_marks = 0
#     for student in students:
#         total_marks += student["marks"]

#         lenth = len(students)
#     average = total_marks / lenth

#     return total_marks, average

# total, avg = calculate_average(students)
# print(f"total: {total}")
# print(f"average: {avg:.2f}")



# students = []

# for i in range(3):
#     name_input = input(f"Enter name of student {i + 1}: ")
    
#     while True:
#         marks_input = input(f"Enter marks of student {i + 1}: ")
#         try:
#             students_marks = int(marks_input)
#             break 
#         except ValueError:
#             print("Marks must be an integer. Please try again.")

#     add_student = {
#         "name": name_input,
#         "marks": students_marks
#     }
#     students.append(add_student)

# def get_top_student(students_list):
#     highest = students_list[0]

#     for i in students_list:
#         if i["marks"] > highest["marks"]:
#             highest = i
#     return highest

# if students:
#     high = get_top_student(students)
#     for i in students:
#         print(f"{i['name']} - {i['marks']}")
#     print(f"Top student: {high['name']} - {high['marks']}")
# else:
#     print("The list is empty!")





# students = []

# for i in range(2):
#     name_input = input(f"Enter name of student {i + 1}: ")
    
#     while True:
#         marks_input = input(f"Enter marks of student {i + 1}: ")
#         try:
#             students_marks = int(marks_input)
#             break 
#         except ValueError:
#             print("Marks must be an integer. Please try again.")

#     add_student = {
#         "name": name_input,
#         "marks": students_marks
#     }
#     students.append(add_student)

# search_input = input("Enter student name to search: ")

# found = False

# for student in students:
#     if search_input == student["name"]:
#         print(f"Found: {student['name']} - {student['marks']}")
#         found = True
#         break

# if found == False:
#     print("Student not found.")




# orders = [
#     {
#         "customer": "Sita",
#         "items": [
#             {"name": "pen", "price": 10, "qty": 5},
#             {"name": "book", "price": 200, "qty": 1},
#         ],
#     },
#     {"customer": "Ram", "items": []},
#     {
#         "customer": "Sita",
#         "items": [
#             {"name": "bag", "price": 500, "qty": 1},
#             {"name": "pencil", "price": 5, "qty": 0},
#         ],
#     },
#     {
#         "customer": "Hari",
#         "items": [
#             {"name": "ruler", "price": -20, "qty": 2},
#             {"name": "eraser", "price": 8, "qty": 10},
#         ],
#     },
# ]


# def order_total(order):
#   total = 0
#   for item in order["items"]:
#     if item["qty"] <= 0 or item["price"] < 0:
#       print(f"Skipped invalid item: {item['name']}")
#     else:
#       total += item["price"] * item["qty"]
#   return total


# def customer_totals(orders):
#   totals = {}
#   for order in orders:
#     customer = order["customer"]
#     cost = order_total(order)
#     if customer in totals:
#       totals[customer] += cost
#     else:
#       totals[customer] = cost
#   return totals


# def top_customer(totals):
#   if not totals:
#     return None
#   return max(totals, key=totals.get)


# for index, order in enumerate(orders, start=1):
#   total = order_total(order)
#   print(f"Order {index} ({order['customer']}): {total}")

# totals = customer_totals(orders)
# for customer, total in totals.items():
#   print(f"{customer}: {total}")

# print(f"Top customer: {top_customer(totals)}")





# secret = 42
# max_attempts = 5
# attempts = 0

# while True:
#     user_input = input("Guess a number between 1 and 100: ").strip()

#     try:
#         guess = int(user_input)
#     except ValueError:
#         print("Please enter a whole number.")
#         continue

#     if guess < 1 or guess > 100:
#         print("Number must be between 1 and 100.")
#         continue

#     attempts += 1

#     if guess == secret:
#         print(f"Correct! You got it in {attempts} attempts")
#         break
#     elif guess < secret:
#         print("Too low")
#     else:
#         print("Too high")

#     if attempts == max_attempts:
#         print(f"Game over. The number was {secret}")
#         break
        




# students = [
#     {"name": "chandar", "marks": 77},
#     {"name": "Bbbb", "marks": 66},
#     {"name": "Cccc", "marks": 55}
# ]


# def get_grade(marks):
#     if marks >= 80:
#         return "A"
#     elif marks >= 60:
#         return "B"
#     elif marks >= 40:
#         return "C"
#     else:
#         return "Fail"


# for student in students:
#     grade = get_grade(student["marks"])
#     print(f"Name: {student['name']}, Marks: {student['marks']}, Grade: {grade}")


# def calc(students):
#     total_marks = 0

#     for student in students:
#         total_marks += student["marks"]

#     average = total_marks / len(students)

#     return total_marks, average


# total, average = calc(students)

# print(f"\nTotal marks: {total}")
# print(f"Average marks: {average}")


# new_student = {
#     "name": "akash",
#     "marks": 77
# }

# students.append(new_student)

# print(f"\nFinal number of students: {len(students)}")




# products = [
#     {"name": "egg", "price": 1001},
#     {"name": "potato", "price": 87},
#     {"name": "tomato", "price": 501}
# ]

# def get_category(price):
#     for i in products:
#         if price >= 1000:
#             return "Expensive"
#         elif price >= 500:
#             return "Normal"
#         else:
#             return "Cheap"

# for product in products:
#     category = get_category(product["price"])
#     print(f"{product['name']} -{product['price']} - {category}")

# def calculate(product):
#     total_price = 0
#     for i in products:
#         total_price += i["price"]
#     return total_price
# print(f"Total Price: {calculate(products)}")

# new_product = {
#     "name": "shampoo",
#     "price": 88
# }
# products.append(new_product)

# product_length = len(products)
# print(f"Number of products: {product_length}")




# students = []

# student_count = int(input("how many students want to add: "))
# for i in range(student_count):
#     name_input = input(f"Enter student name {i+1}: ")
#     marks_input = int(input(f"Enter students marks {i+1}: "))

#     add_student = {
#         "name": name_input,
#         "marks": marks_input
#     }
#     students.append(add_student)

# def get_result(marks):
#     if marks >= 80:
#         return "Excellent"
#     elif marks >= 40:
#         return "Pass"
#     else:
#         return "Fail"

# for mark in students:
#     result = get_result(mark["marks"])
#     print(f"\n{mark['name']} - {mark['marks']} - {result}")

# def average(marks):
#     total_marks = 0
#     length = len(students)

#     for i in students:
#         total_marks += i["marks"]
   
#     average_marks = total_marks / length

#     return average_marks

# print(f"\nAverage marks: {average(students):.2f}")




# expenses = []

# while True:
#     user_input = (input("Enter Expenses: ")).lower()
#     if user_input == "done":
#         break
#     try:
#         expense_input = float(user_input)
#     except ValueError:
#         print("Plz.. Enter only integers!")
#         continue
#     expenses.append(expense_input)

# def calculate_expenses(expenses):
#     total_expense = 0
#     highest_expense = expenses[0]
#     lowest_expense = expenses[0]

#     for expense in expenses:
#         total_expense += expense

#         if highest_expense < expense:
#             highest_expense = expense
#         if lowest_expense > expense:
#             lowest_expense = expense
#     average_expense = total_expense / len(expenses)

#     return total_expense, highest_expense, lowest_expense, average_expense

# if expenses:
#     total, highest, lowest, average = calculate_expenses(expenses)
#     print(f"Total expense: {total}")
#     print(f"Highest expense: {highest}")
#     print(f"Lowest expense: {lowest}")
#     print(f"Average expense: {average}")
# else:
#     print("Expense list is empty!")




# students = []

# while True:
#     students_name = input("Enter students name: ").lower()
#     if students_name == "done":
#         break
#     marks_input = input("Enter students marks: ")
#     try: 
#         students_marks = int(marks_input)
#     except ValueError:
#         print("enter valid value!")
#         continue

#     if students_marks < 0:
#         print("only positive values are valid!")
#         continue

#     add_student = {
#         "name": students_name,
#         "marks": students_marks
#     }
#     students.append(add_student)

# def find_student(students):
#     student_find_input = input("find student by name: ").lower()
#     for i in students:
#         if student_find_input == i["name"]:
#             print(f"\n{i['name']} - {i['marks']}")
#             return
#     print("Student not found!")

# find_student(students)




# students = []

# while True:
#   student_name = input("Enter student name: ").lower()
#   if student_name == "done":
#     break

#   marks_input = input("Enter student marks: ")
#   try:
#     student_marks = float(marks_input)
#   except ValueError:
#     print("Invalid input! Try again.")
#     continue

#   if student_marks < 0:
#     print("Enter marks greater than zero.")
#     continue

#   new_student = {"name": student_name,
#                  "marks": student_marks}
  
#   students.append(new_student)

# update_name_input = input("\nEnter name for update: ").lower()

# for student in students:
#   if update_name_input == student["name"]:
#     try:
#       new_marks = float(input(f"Enter new marks for '{student['name']}': "))
#       if new_marks > 0:
#         student["marks"] = new_marks
#         print("Marks updated successfully.")
#       else:
#         print("Marks must be greater than zero.")
#     except ValueError:
#       print("Invalid input!")
#     break
# else:
#   print("Student not found!")

# print("\n--- Final Student List ---")
# for i in students:
#   print(f"{i['name']} - {i['marks']}")





# cart = []

# while True:
#     product_name = input("Enter name of product: ").lower()
#     if product_name == "done":
#         break

#     price_input = input("Enter price of product: ")
#     quantity_input = input("Enter quantity of product: ")

#     try:
#         product_price = float(price_input)
#         product_quantity = int(quantity_input)
#     except ValueError:
#         print("Enter valid price and quantity!")
#         continue

#     if product_price <= 0 and product_quantity <= 0:
#         print("Price and Quantity must be greater than Zero.")
#         continue

#     add_product = {
#         "name": product_name,
#         "price": product_price,
#         "quantity": product_quantity
#     }

#     cart.append(add_product)


# def calculate_price(cart):
#     total_price = 0
#     for i in cart:
#         total_price += i["price"] * i["quantity"]
#     return total_price
# if cart:
#     for i in cart:
#         subtotal = i["price"] * i["quantity"]
#         print(f"{i['name'].capitalize()} (x{i['quantity']}) - ${subtotal:.2f}")
#     total = calculate_price(cart)
#     print(f"Total: ${total:.2f}")
# else:
#     print("Cart is empty!")




# balance = 0.0

# while True:
#     action = input(
#         "\n[1] - Deposit money, [2] - Withdraw money\n"
#         "[3] - Check balance, [4] - Exit\n"
#         "Choose operation: "
#     )

#     if action == "1":
#         try:
#             deposit_amount = float(input("Enter amount for deposit: "))
#         except ValueError:
#             print("Enter a valid amount!")
#             continue

#         if deposit_amount <= 0:
#             print("Enter a deposit amount greater than zero.")
#             continue

#         balance += deposit_amount
#         print(f"Deposited: {deposit_amount:.2f}")

#     elif action == "2":
#         try:
#             withdraw_amount = float(input("Enter withdraw amount: "))
#         except ValueError:
#             print("Enter a valid withdraw amount!")
#             continue

#         if withdraw_amount <= 0:
#             print("Enter a withdraw amount greater than zero.")
#             continue

#         if balance < withdraw_amount:
#             print("Insufficient balance!")
#             continue

#         balance -= withdraw_amount
#         print(f"Withdrew: {withdraw_amount:.2f}")

#     elif action == "3":
#         print(f"Current balance: {balance:.2f}")

#     elif action == "4":
#         print(f"Final balance: {balance:.2f}")
#         break

#     else:
#         print("Choose action 1 to 4 only!")





# expenses = []

# while True:
#     action = input("[1] - Add expense, [2] - Show expenses\n[3] - Show total per category, [4] - Delete expense\n[5] - Quit\nChoose action: ")

#     if action == "1":
#         category_input = input("Enter item name: ")

#         amount = input("Enter amount of item: ")
#         try:
#             amount_input = float(amount)
#         except ValueError:
#             print("Invalid value! ")
#             continue
#         if amount_input <= 0:
#             print("Invlaid amount!")
#             continue
#         add_expense = {
#             "category": category_input,
#             "amount": amount_input
#         }
#         expenses.append(add_expense)

#     elif action == "2":
#         for i in expenses:
#             print(f"{i['category']} - ${['amount']}")

#     elif action == "3":
#         total_expense = 0
#         for i in expenses:
#             total_expense += i["amount"]
#             print(f"Total Expense: {total_expense}")

#     elif action == "4":
#         if not expenses:
#             print("No expenses to delete!")
#             continue

#         for index, item in enumerate(expenses, start=1):
#             print(f"[{index}] {item['category']} - ${item['amount']:.2f}")

#         try:
#             choice = int(input("Enter the number to delete: "))
#             if 1 <= choice <= len(expenses):
#                 deleted = expenses.pop(choice - 1)
#                 print(f"Deleted: {deleted['category']} - ${deleted['amount']:.2f}")
#             else:
#                 print("Number out of range!")
#         except ValueError:
#             print("Please enter a valid number!")


#     elif action == "5":
#         print("Goodbye!")
#         break

#     else:
#         print("Please choose a valid option (1-5).")





# def add_expense(expenses):
#     category = input("Category: ").strip().lower()
#     if category == "":
#         print("Category cannot be empty.")
#         return

#     amount_text = input("Amount: ").strip()
#     try:
#         amount = int(amount_text)
#     except ValueError:
#         print("Amount must be a whole number.")
#         return

#     if amount <= 0:
#         print("Amount must be greater than zero.")
#         return

#     expenses.append({"category": category, "amount": amount})
#     print("Expense added.")


# def show_expenses(expenses):
#     if not expenses:
#         print("No expenses yet.")
#         return
#     for number, expense in enumerate(expenses, start=1):
#         print(f"{number}. {expense['category']} - {expense['amount']}")


# def show_totals(expenses):
#     if not expenses:
#         print("No expenses yet.")
#         return

#     totals = {}
#     for expense in expenses:
#         category = expense["category"]
#         if category in totals:
#             totals[category] += expense["amount"]
#         else:
#             totals[category] = expense["amount"]

#     for category, total in totals.items():
#         print(f"{category}: {total}")
#     print(f"Grand total: {sum(totals.values())}")


# def delete_expense(expenses):
#     if not expenses:
#         print("No expenses to delete.")
#         return

#     show_expenses(expenses)
#     choice = input("Number to delete: ").strip()
#     try:
#         number = int(choice)
#     except ValueError:
#         print("Please enter a valid number.")
#         return

#     if number < 1 or number > len(expenses):
#         print(f"Enter a number between 1 and {len(expenses)}.")
#         return

#     removed = expenses.pop(number - 1)
#     print(f"Deleted: {removed['category']} - {removed['amount']}")


# def main():
#     expenses = []
#     while True:
#         print("\n1. Add expense")
#         print("2. Show expenses")
#         print("3. Show total per category")
#         print("4. Delete expense")
#         print("5. Quit")
#         choice = input("Choose: ").strip()

#         if choice == "1":
#             add_expense(expenses)
#         elif choice == "2":
#             show_expenses(expenses)
#         elif choice == "3":
#             show_totals(expenses)
#         elif choice == "4":
#             delete_expense(expenses)
#         elif choice == "5":
#             print("Goodbye!")
#             break
#         else:
#             print("Invalid choice. Please enter 1 to 5.")


# main()


# questions = [
#     {
#         "question": "What is the capital city of France?",
#         "options": ["Berlin", "Paris", "Madrid"],
#         "answer": 1,
#     },
#     {
#         "question": "Which planet is known as the Red Planet?",
#         "options": ["Mars", "Venus", "Jupiter"],
#         "answer": 0,
#     },
#     {
#         "question": "What is the chemical symbol for water?",
#         "options": ["CO2", "O2", "H2O"],
#         "answer": 2,
#     },
#     {
#         "question": "How many continents are there on Earth?",
#         "options": ["5", "7", "6"],
#         "answer": 1,
#     },
# ]


# def play_quiz(questions):
#     score = 0
#     total = len(questions)
#     question_number = 1

#     for q in questions:
#         print(f"\nQuestion {question_number}: {q['question']}")
#         print(f"  1. {q['options'][0]}")
#         print(f"  2. {q['options'][1]}")
#         print(f"  3. {q['options'][2]}")

#         while True:
#             user_input = input("Your answer (1-3): ").strip()
#             try:
#                 choice = int(user_input)
#                 if choice >= 1 and choice <= 3:
#                     break
#                 else:
#                     print("Invalid option! Please enter 1, 2, or 3.")
#             except ValueError:
#                 print("Invalid input! Please enter a number.")

#         if choice - 1 == q["answer"]:
#             score += 1
#             print("Correct!")
#         else:
#             correct_index = q["answer"]
#             correct_text = q["options"][correct_index]
#             print(f"Wrong! The answer was {correct_text}.")

#         question_number += 1

#     print(f"\nScore: {score} out of {total}")
#     return score


# def show_high_score(score):
#     if score is None:
#         print("\nNo games played yet! Play a quiz to set a high score.")
#     else:
#         print(f"\nHigh Score: {score}")


# def add_question(questions):
#     while True:
#         new_question = input("\nEnter the question text: ").strip()
#         if new_question != "":
#             break
#         print("Question text cannot be empty!")

#     new_options = []
#     option_number = 1

#     while option_number <= 3:
#         option = input(f"Enter option {option_number}: ").strip()
#         if option != "":
#             new_options.append(option)
#             option_number += 1
#         else:
#             print("Option text cannot be empty!")

#     while True:
#         correct_input = input("Which option is correct? (1-3): ").strip()
#         try:
#             correct_choice = int(correct_input)
#             if correct_choice >= 1 and correct_choice <= 3:
#                 break
#             else:
#                 print("Invalid choice! Please enter 1, 2, or 3.")
#         except ValueError:
#             print("Invalid input! Please enter a number.")

#     new_item = {
#         "question": new_question,
#         "options": new_options,
#         "answer": correct_choice - 1,
#     }
#     questions.append(new_item)
#     print("Question added successfully!")


# high_score = None

# while True:
#     print("\n--- QUIZ MENU ---")
#     print("1. Play quiz")
#     print("2. Show high score")
#     print("3. Add a question")
#     print("4. Quit")

#     choice = input("Choose an option (1-4): ").strip()

#     if choice == "1":
#         current_score = play_quiz(questions)
#         if high_score is None or current_score > high_score:
#             high_score = current_score
#     elif choice == "2":
#         show_high_score(high_score)
#     elif choice == "3":
#         add_question(questions)
#     elif choice == "4":
#         print("Thanks for playing! Goodbye.")
#         break
#     else:
#         print("Invalid menu choice! Please enter 1, 2, 3, or 4.")




# accounts = {
#     "A101": {"owner": "Sita", "balance": 5000},
#     "A102": {"owner": "Ram", "balance": 200},
# }


# def open_account(accounts, acc_id, owner):
#     if acc_id == "" or owner == "":
#         return "Account id and owner cannot be empty."
#     if acc_id in accounts:
#         return "Account id already exists."
#     accounts[acc_id] = {"owner": owner, "balance": 0}
#     return None


# def deposit(accounts, acc_id, amount):
#     if acc_id not in accounts:
#         return "Account not found."
#     if amount <= 0:
#         return "Amount must be greater than zero."
#     accounts[acc_id]["balance"] += amount
#     return None


# def withdraw(accounts, acc_id, amount):
#     if acc_id not in accounts:
#         return "Account not found."
#     if amount <= 0:
#         return "Amount must be greater than zero."
#     if accounts[acc_id]["balance"] < amount:
#         return "Insufficient funds."
#     accounts[acc_id]["balance"] -= amount
#     return None


# def transfer(accounts, from_id, to_id, amount):
#     # Step 1: check EVERYTHING first
#     if from_id not in accounts:
#         return "Sender account not found."
#     if to_id not in accounts:
#         return "Receiver account not found."
#     if from_id == to_id:
#         return "Cannot transfer to the same account."
#     if amount <= 0:
#         return "Amount must be greater than zero."
#     if accounts[from_id]["balance"] < amount:
#         return "Insufficient funds."

#     # Step 2: only now change the balances
#     accounts[from_id]["balance"] -= amount
#     accounts[to_id]["balance"] += amount
#     return None


# def show_accounts(accounts):
#     if not accounts:
#         print("No accounts yet.")
#         return
#     for acc_id, info in accounts.items():
#         print(f"{acc_id} | {info['owner']} | balance: {info['balance']}")


# def ask_amount():
#     text = input("Amount: ").strip()
#     try:
#         return int(text)
#     except ValueError:
#         print("Amount must be a whole number.")
#         return None


# def report(error, success_message):
#     if error is None:
#         print(success_message)
#     else:
#         print(error)


# def main():
#     while True:
#         print("\n1. Open account")
#         print("2. Deposit")
#         print("3. Withdraw")
#         print("4. Transfer")
#         print("5. Show all accounts")
#         print("6. Quit")
#         choice = input("Choose: ").strip()

#         if choice == "1":
#             acc_id = input("New account id: ").strip()
#             owner = input("Owner name: ").strip()
#             report(open_account(accounts, acc_id, owner), "Account opened.")

#         elif choice == "2":
#             acc_id = input("Account id: ").strip()
#             amount = ask_amount()
#             if amount is not None:
#                 report(deposit(accounts, acc_id, amount), "Deposit successful.")

#         elif choice == "3":
#             acc_id = input("Account id: ").strip()
#             amount = ask_amount()
#             if amount is not None:
#                 report(withdraw(accounts, acc_id, amount), "Withdrawal successful.")

#         elif choice == "4":
#             from_id = input("From account id: ").strip()
#             to_id = input("To account id: ").strip()
#             amount = ask_amount()
#             if amount is not None:
#                 report(transfer(accounts, from_id, to_id, amount), "Transfer successful.")

#         elif choice == "5":
#             show_accounts(accounts)

#         elif choice == "6":
#             print("Goodbye!")
#             break

#         else:
#             print("Invalid choice. Please enter 1 to 6.")


# main()




# students_list = []

# def add_student(students_list):
#     while True:
#         name_input = input("Enter student name: ").strip()
#         roll_no = input("Enter student roll no.: ").strip()

#         if any(student["roll_no"] == roll_no for student in students_list):
#             print("The roll number already exists. Try with a new one!")
#             continue

#         marks = input("Enter student marks: ").strip()
#         try:
#             marks_input = float(marks)
#         except ValueError:
#             print("Not valid! Please enter a number.")
#             continue

#         if marks_input < 0 or marks_input > 100:
#             print("Marks must be between 0 and 100. Try again!")
#             continue

#         new_student = {
#             "roll_no": roll_no,
#             "name": name_input,
#             "marks": marks_input
#         }
#         students_list.append(new_student)
#         print(f"Successfully added {name_input}!\n")
#         break

# def show_student(students_list):
#     if not students_list:
#         print("\nStudent list is empty!\n")
#     else:
#         print("\n--- Registered Students ---")
#         for i in students_list:
#             print(f"Roll no. {i['roll_no']}: {i['name']} - {i['marks']}")
#         print("-" * 27 + "\n")

# def calculate_grades(students_list):
#     if not students_list:
#         print("\nStudent list is empty!\n")
#         return
#     print("\n--- Student Grades ---")
#     for mark in students_list:
#         score = mark["marks"]
#         if score >= 80:
#             grade = "A"
#         elif score >= 60:
#             grade = "B"
#         elif score >= 40:
#             grade = "C"
#         else:
#             grade = "Fail"
#         print(f"Roll no. {mark['roll_no']}: {mark['name']} - Grade \"{grade}\"")
#     print("-" * 22 + "\n")

# def calculate_average(students_list):
#     if not students_list:
#         return 0.0
#     total_marks = sum(student["marks"] for student in students_list)
#     return total_marks / len(students_list)

# def show_high_low(students_list):
#     if not students_list:
#         print("\nStudent list is empty!\n")
#         return
#     highest = students_list[0]
#     lowest = students_list[0]
#     for student in students_list:
#         if student["marks"] > highest["marks"]:
#             highest = student
#         if student["marks"] < lowest["marks"]:
#             lowest = student
#     print("\n--- Class Performance Highlights ---")
#     print(f"Highest Scorer: {highest['name']} (Roll: {highest['roll_no']}) with {highest['marks']} marks")
#     print(f"Lowest Scorer: {lowest['name']} (Roll: {lowest['roll_no']}) with {lowest['marks']} marks")
#     print("-" * 38 + "\n")

# def search_student(students_list):
#     if not students_list:
#         print("\nStudent list is empty!\n")
#         return

#     roll_no_input = input("Enter roll no. to search student: ").strip()
    
#     if not roll_no_input.isdigit() or int(roll_no_input) <= 0:
#         print("Invalid Value! Please enter a positive number.\n")
#         return

#     for student in students_list:
#         if roll_no_input == student["roll_no"]:
#             print("\n--- Student Found ---")
#             print(f"Roll no. {student['roll_no']}: {student['name']} - {student['marks']}")
#             print("-" * 21 + "\n")
#             return  
        
#     print(f"\nRoll no. {roll_no_input} does not exist.\n")

# while True:
#     print("1. Add Student")
#     print("2. Show All Students")
#     print("3. Calculate Grades")
#     print("4. Show Class Average")
#     print("5. Show Highest & Lowest Scorers")
#     print("6. Search Student")
#     print("7. Exit")
    
#     choice = input("Choose an option (1-7): ").strip()
    
#     if choice == '1':
#         add_student(students_list)
#     elif choice == '2':
#         show_student(students_list)
#     elif choice == '3':
#         calculate_grades(students_list)
#     elif choice == '4':
#         avg = calculate_average(students_list)
#         print(f"\nClass Average Marks: {avg:.2f}\n")
#     elif choice == '5':
#         show_high_low(students_list)
#     elif choice == '6':
#         search_student(students_list)
#     elif choice == '7':
#         print("\nExiting program. Final Student List:")
#         show_student(students_list)
#         print("Goodbye!")
#         break
#     else:
#         print("\nInvalid choice! Please select between 1 and 7.\n")







# def student_result(name, marks, total_marks):
    
#     percentage = (marks / total_marks)* 100
#     if percentage >= 80:
#         grade = "A"
#     elif percentage >=60:
#         grade = "B"
#     elif percentage >= 40:
#         grade = "C"
#     else:
#         grade = "Fail"

#     return name, grade, percentage
# name, grade, percentage, = student_result("Alok", 70, 100)

# print(f"Name: {name}")
# print(f"Percentage: {percentage}")
# print(f"Grade: {grade}")




# def calculate_salary(name, basic_salary, bonus):
#     final_salary = basic_salary + bonus

#     overview = {
#         "name": name,
#         "basic_salary": basic_salary,
#         "bonus": bonus,
#         "final_salary": final_salary
#     }
#     return overview

# view = calculate_salary("Chandar", 50000, 5000)

# print(view)



# def analyse_student(name, math, science, english):
#     total_marks = math + science + english
#     average_marks = total_marks / 3

#     if average_marks >= 80:
#         grade = "A"
#     elif average_marks >= 60:
#         grade = "B"
#     elif average_marks >= 40:
#         grade = "C"
#     else:
#         grade = "Fail"

#     result = {
#         "name": name,
#         "total": total_marks,
#         "average": average_marks,
#         "grade": grade
#     }
#     return result

# result = analyse_student("Dipesh sinse", 80, 49, 67)
# print(result)




# temps = [28, 31, 35, 22, 30, 33, 27]

# def average(temps):
#     if not temps:
#         return None
#     total_temp = 0
#     temps_length = len(temps)
#     for temp in temps:
#         total_temp += temp
#         return total_temp / temps_length

# def highest(temps):
#     if not temps:
#         return None
    
#     highest = temps[0]
#     for temp in temps:
#         if temp > highest:
#             highest = temp
#     return highest

# def hot_days(temps):
#     count = 0
#     for temp in temps:
#         if temp > 30:
#             count += 1
#     return count


# print(f"Average: {average(temps):.2f}")
# print(f"Highest: {highest(temps)}")
# print(f"Hot days: {hot_days(temps)}")




# Question no.1

# attendance = {
#     "Sita": ["P", "p", "A", "P"],
#     "Ram": [],
#     "Hari": ["A", " a ", "L", "X", "P"],
# }


# def clean(status):
#     cleaned = status.strip().upper()
#     if cleaned in ("P", "A", "L"):
#         return cleaned
#     return None


# def attendance_percent(records):
#     present_count = 0
#     valid_count = 0

#     for record in records:
#         status = clean(record)
#         if status is not None:
#             valid_count += 1
#             if status in ("P", "L"):
#                 present_count += 1

#     if valid_count == 0:
#         return None

#     return (present_count / valid_count) * 100


# def students_below(attendance, limit):
#     below_limit = []

#     for student, records in attendance.items():
#         percent = attendance_percent(records)
#         if percent is not None and percent < limit:
#             below_limit.append(student)

#     return below_limit


# for student, records in attendance.items():
#     percent = attendance_percent(records)
#     if percent is None:
#         print(f"{student}: no valid records")
#     else:
#         print(f"{student}: {percent:.1f}%")


# Question no.2

# contacts = [
#     {"name": "MyLove", "phone_no": "9850403148"}
# ]


# def add_contact(contacts):
#     while True:
#         name_input = input("Enter name: ").strip().title()
#         if not name_input:
#             print("Cannot be empty!")
#             continue

#         if any(contact["name"] == name_input for contact in contacts):
#             print("Already exists! Try again!")
#             continue
#         break

#     while True:
#         number_input = input("Enter phone number: ").strip()

#         if number_input.isdigit() and len(number_input) == 10:
#             new_contact = {
#                 "name": name_input,
#                 "phone_no": number_input
#             }
#             contacts.append(new_contact)
#             print("Contact added successfully.")
#             break
#         else:
#             print("Phone number must be equal to 10 digits.")


# def find_and_delete(contacts):
#     if not contacts:
#         print("Contact list is empty!")
#         return

#     while True:
#         search_contact = input("Enter name to find contact: ").strip().lower()
#         if not search_contact:
#             print("Name cannot be empty! Try again!")
#             continue

#         for contact in contacts:
#             if contact["name"].lower() == search_contact:
#                 print(f"Found: {contact['name']} - {contact['phone_no']}")
#                 confirm = input("Delete this contact? (y/n): ").strip().lower()
#                 if confirm == "y":
#                     contacts.remove(contact)
#                     print("Contact deleted successfully.")
#                 else:
#                     print("Deleting canceled.")
#                 return

#         print("Contact not found. Try again.")


# def show_contact(contacts):
#     if not contacts:
#         print("Contact list is empty!")
#         return

#     for contact in contacts:
#         print(f"{contact['name']} - {contact['phone_no']}")


# def main():
#     while True:
#         print("\n[1] - Add contact\n[2] - Find and Delete contact\n[3] - Show contact\n[4] - Exit")
#         choose = input("Choose: ").strip()

#         if choose == "1":
#             add_contact(contacts)
#         elif choose == "2":
#             find_and_delete(contacts)
#         elif choose == "3":
#             show_contact(contacts)
#         elif choose == "4":
#             print("Bye!")
#             break
#         else:
#             print("Invalid choice, choose between 1 - 4.")

# main()





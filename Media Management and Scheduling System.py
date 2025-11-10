import csv                       #to save csv file 
from datetime import datetime    #library of date & time 


# Initialize data

users = {}        # username: password in form of dictionary 
posts_list = []   # post list 


# USER AUTHENTICATION SYSTEM

def register_user():
    print("\n--- Register New User ---")

    username = input("Enter username: ")

    if username in users:                                                                                           # Check if the entered username already exists in the 'users' dictionary
        print("⚠ Username already exists! Try logging in.")
        return                                                                                                      # Exit the function if the username is already taken (return has no value thats why it is used to exit the fucntion)
    
    password = input("Enter password: ")                                                                            # Ask the user to enter a password for the new account
    users[username] = password                                                                                      # Store the username and password pair in the 'users' dictionary . it will save this as  ( username : pass )
    print("✅ User registered successfully!")

def login_user():
    print("\n--- User Login ---")
    username = input("Enter username: ")
    password = input("Enter password: ")
    
    if users.get(username) == password:                                                                             # Check if the username exists in the 'users' dictionary and if the stored password matches the entered one
        print("Welcome :", username)                                                                                # dictionary.get() is a function of dictionary to call the value of any existing element in dictionary 
        main_menu(username)                                                                                         # Call the main_menu function and pass the username as an argument

    else:
        print(" Invalid username or password. Try again.")



# VALIDATION HELPERS

def validate_date():
    while True:
        date_str = input("Enter Date (YYYY-MM-DD): ")
        
        try:
        #If the code inside try runs fine → everything continues normally. But if an error (called an exception) happens → Python jumps to the except block instead of crashing your whole program.
        # datetime.strptime() checks if the format is correct
        #   %Y → 4-digit year  (python built in functions)
        #   %m → 2-digit month
        #   %d → 2-digit day
            datetime.strptime(date_str, "%Y-%m-%d")
            
            # If conversion works, return the valid date string
            return date_str
        
        # If the format is wrong or invalid (like 2025/11/06 or 2025-13-40)
        # a ValueError will occur — so the program jumps to this except block
        except ValueError:
            # Display an error message and loop again to re-enter the date
            print("⚠ Invalid date format! Please use YYYY-MM-DD.")


def validate_time():
    while True:
        time_str = input("Enter Time (HH:MM): ")
        
        try:
            # Try converting the entered string to a time object
            # "%H:%M" means:
            #   %H → hour (00–23)   → 24-hour format
            #   %M → minute (00–59)
            # If the format is wrong, Python will raise a ValueError
            datetime.strptime(time_str, "%H:%M")
            
            # If no error occurs, return the valid time string
            return time_str
        
        except ValueError:
            # This block runs if conversion fails (invalid format)
            print("⚠ Invalid time format! Please use HH:MM (24-hour).")



# MAIN MENU

def main_menu(username):
    while True:
        print("\n===== MEDIA MANAGEMENT SOFTWARE (Logged in as: ",{username})
        print("1. Manage Posts")
        print("2. View All Posts")
        print("3. Export Posts (CSV)")
        print("4. Logout")
        choice = input("Enter your choice: ")

        if choice == "1":
            manage_posts()
        elif choice == "2":
            view_posts()
        elif choice == "3":
            export_posts()
        elif choice == "4":
            print("Logging out...")
            break
        else:
            print("⚠ Invalid choice! Try again.")


# MANAGE POSTS

def manage_posts():
    while True:
        print("\n----- POST MANAGEMENT -----")
        print("1. Add New Post")
        print("2. Edit Post")
        print("3. Delete Post")
        print("4. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_post()
        elif choice == "2":
            edit_post()
        elif choice == "3":
            delete_post()
        elif choice == "4":
            break
        else:
            print("⚠ Invalid choice! Please try again.")

def add_post():
    print("\n--- Add New Post ---")           # Ask the user for inputs 
    title = input("Enter Post Title: ")
    caption = input("Enter Caption: ")
    date = validate_date()
    time = validate_time()

    post = {                           # Create a dictionary to store all post details under key-value pairs
        "Title": title,
        "Caption": caption,
        "Date": date,
        "Time": time,
    }
    posts_list.append(post)            # Add (append) this new post dictionary to the list of posts
    print("✅ Post added successfully!")

def view_posts():
    print("\n--- All Scheduled Posts ---")
    if not posts_list:
        print("No posts available.")
    else:
        i = 1                                                    # start counting from 1 manually
        for post in posts_list:                                  #loop for printing all the post in the list one bt one with all data 
            print("\nPost #", i)
            print("Title   :", post['Title'])
            print("Caption :", post['Caption'])
            print("Date    :", post['Date'])
            print("Time    :", post['Time'])
            
            i += 1  # increase counter for next post


def edit_post():
    view_posts()
    if not posts_list:
        return
    try:            #If the code inside try runs fine → everything continues normally. But if an error (called an exception) happens → Python jumps to the except block instead of crashing your whole program.
        index = int(input("\nEnter the post number to edit: ")) - 1           # Subtract 1 because list indexes start from 0, but users count from 1
        if 0 <= index < len(posts_list):                                                  # Check if the entered index is within the valid range of the list, len of post list means the number of posts present in the post list 
            post = posts_list[index]                                          #post variable is assigned to the specific post of specific index so that the changes are donein the specific post dictonary 
            print("\nWhich field would you like to edit?")
            print("1. Title")
            print("2. Caption")
            print("3. Date")
            print("4. Time")
            choice = input("Enter your choice: ")

            if choice == "1":
                post["Title"] = input("Enter new Title: ")                     #changes are only done in the specific field of the dictinary 
            elif choice == "2":
                post["Caption"] = input("Enter new Caption: ")
            elif choice == "3":
                post["Date"] = validate_date()
            elif choice == "4":
                post["Time"] = validate_time()
            else:
                print("⚠ Invalid choice!")

            print("✅ Post updated successfully!")
        else:
            print("⚠ Invalid post number!")
    except ValueError:
        print("⚠ Please enter a valid number.")

def delete_post():
    view_posts()
    if not posts_list:
        return
    try:
        index = int(input("\nEnter post number to delete: ")) - 1
        if 0 <= index < len(posts_list):                                      # Subtract 1 because list indexes start from 0, but users count from 1
            
            deleted = posts_list.pop(index)                                   # list.pop is used to delete specific element from the dictionary 
            
            print("✅ Deleted post ", deleted['Title'] , "successfully!")
        else:
            print("⚠ Invalid post number!")
    except ValueError:
        print("⚠ Please enter a valid number.")


# EXPORT POSTS

def export_posts():
    export_folder = r"E:\NEDUET\semester #3\programming languages\python project\exported data csv file"         # Define the folder path where the exported CSV file will be saved
    filename = input("Enter the file name to save (without extension): ").strip()
    export_path = export_folder + "\\" + filename + ".csv"                                                       # Create the full export file path by joining the folder path, file name, and ".csv" extension

    with open(export_path, "w") as f:                                                                            #to safely open the file after it is saved if we dont do this the file will not be saved and opened 
        writer = csv.DictWriter(f, fieldnames=["Title", "Caption", "Date", "Time"])                              # csv.DictWriter is a built-in csv module that helps you write data stored in dictionaries into a CSV (Comma-Separated Values) file. f is used to pass multiple outputs at the same time 
        writer.writeheader()                                                                                     # headera are taken from the dictwritter 
        writer.writerows(posts_list)                                                                             # rows data is collected from post list 
    
    print("✅ Posts exported successfully to:" , export_path)


# PROGRAM START

def main():
    while True:
        print("\n===== MEDIA CORE LOGIN SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            register_user()
        elif choice == "2":
            login_user()
        elif choice == "3":
            print("Exiting program...")
            break
        else:
            print("⚠ Invalid choice! Try again.")

main()  # call function 
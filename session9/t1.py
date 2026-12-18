#TASK 1.
# <p>Write 'library_register.py' that starts with a list `shelf` of 8 fictional book titles and runs a
# #while-loop menu with Show shelf, Issue a book and Exit. Issuing removes the typed title with `remove()`, 
# and the program prints a message if the title is not on the shelf. Hint: `remove()` fails for a missing item, 
# so check `if title in shelf:` first. Constraint: Do not use try/except.</p>

shelf=["Python","Java","HTML","CSS","JavaScript","C#","C","PHP"]

while True:
    print("1. Show Shelf")
    print("2. Issue a book ")
    print("3. Exit")
    choice =(input("Enter your choice : "))

    if choice =="1" :
        print("Available Books : ")
        print(shelf)

    elif choice == "2" :
        book =(input("Enter Book title :"))
        if book in shelf :
            shelf.remove(book)
            print("Book issued successfully !")
        else :
            print("Book not found on self.")
        
    elif choice == "3" :
        print("Thank you !") 
        break

    else :
        print("Invaild chioce ! please try again.") 


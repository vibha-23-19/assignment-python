# TASK 3.
#<p>Add a 'Remove last title' option to 'library_register.py' that uses `pop()` to take the last book off the 
# shelf and prints its title, or prints 'Shelf is empty' when there is nothing to remove. Hint: `pop()` on an 
# empty list gives an error, so check that the list has items first.</p>

shelf=["Python","Java","HTML","CSS","JavaScript","C#","C","PHP"]

while True:
    print("1. Show Shelf")
    print("2. Issue a book ")
    print("3. Add book")
    print("4. Remove the book ")
    print("6. Exit")
    choice =(input("Enter your choice : "))

    if choice =="1" :
        print("Shelf",shelf)

    elif choice == "2":
        title =(input("Enter Book title :"))
        if title in shelf :
            shelf.remove(title)
            print("Book issued successfully !")
        else :
            print("Book not found on self.")
        
    elif choice == "3":
        title=(input("Add a new book : "))
        position=(int(input("Position :")))
        if position==0:
            shelf.insert(0,title)
        else :
            shelf.append(title)
        print("Shelf",shelf)

    elif choice == "4":
        if len(shelf)>0:
            last = shelf.pop()
            print("Remove a book : ",last)
        else:
            print("Shelf is empty")

    elif choice == "5":
        print("Thank you ! Visit again. ")
        break

    else :
        print("Invaild chioce ! please try again.") 

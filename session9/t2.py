# TASK 2.
#<p>Add an 'Add book' option to 'library_register.py' that asks for a title and a position: typing 0 puts the 
#title at the top of the shelf using `insert(0, title)`, and any other number puts it at the end using `append()`. 
#Show the shelf after the change.</p>


shelf=["Python","Java","HTML","CSS","JavaScript","C#","C","PHP"]

while True:
    print("1. Show Shelf")
    print("2. Issue a book ")
    print("3. Add book")
    print("4. Exit")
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
        print("Thank you ! Visit again. ")
        break

    else :
        print("Invaild chioce ! please try again.") 
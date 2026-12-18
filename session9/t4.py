#TASK 4.
#<p>Finish 'library_register.py' with a 'Sort shelf' option that first prints the titles from Z to A using
#`sorted(shelf, reverse=True)` without changing the shelf, then rearranges the stored shelf A to Z using `shelf.sort()`.
#Run one session using every option and paste the output as a comment at the end of the file. Hint: `sort()` 
#returns None, so never write `shelf = shelf.sort()`.</p>


shelf=["Python","Java","HTML","CSS","JavaScript","C#","C","PHP"]

while True:
    print("1. Show Shelf")
    print("2. Issue a book ")
    print("3. Add book")
    print("4. Remove the book ")
    print("5. Sort shelf")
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
        print("Z to A : ",sorted(shelf, reverse=True))
        shelf.sort()
        print("A to Z Shelf :" , shelf)

    elif choice == "6":    
        print("Thank you ! Visit again. ")
        break

    else :
        print("Invaild chioce ! please try again.") 
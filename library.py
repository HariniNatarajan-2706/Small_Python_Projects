library = [
    ("Wings of Fire", "Abdul Kalam"),
    ("Atomic Habits", "James Clear"),
    ("Python Basics", "John Smith"),
    ("The Alchemist", "Paulo Coelho"),
    ("Rich Dad Poor Dad", "Robert Kiyosaki")
    ]

while True:

    print("\n1. Borrow Book")
    print("2. Return Book")
    print("3. View Books")
    print("4. Exit")

    choice = int(input("Enter Choice : "))

    match choice:
        case 1:
            book = input("Enter Book Name : ")
            found = False
            for item in library:
                if item[0].lower() == book.lower():
                    print("Book Available")
                    print("Author :", item[1])
                    print("Borrowing Charge : Rs.50")
                    library.remove(item)
                    print("Book Borrowed Successfully")
                    found = True
                    break
            if found == False:
                print("Book Not Available. Come Later.")
        case 2:
            book = input("Enter Book Name : ")
            author = input("Enter Author Name : ")
            library.append((book, author))
            print("Book Returned Successfully")
        case 3:
            for item in library:
                print(item[0], "-", item[1])
        case 4:
            print("Thank You")
            break
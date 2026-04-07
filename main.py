def main():
    # initialize  ooklist
    bookList = []

    choice = 0
    while choice !=4:
        print("*** Books Manager ***")
        print("1) Add a book")
        print("2) Lookup a book")
        print("3) Display books")
        print("4) Qiut")
        choice = int(input())

        if choice == 1:
            print("Adding a book...")
            nBook = input("Enter the name of the book >>>")
            nAuthor = input("Enter the name of the author >>>")
            nPages = input("Enter the number of the pages >>>")
            bookList.append([nBook, nAuthor, nPages])
        elif choice == 2:
            print("Looking up for a book...")
            keyword = input("Enter Search Term:")
            for book in bookList:
                if keyword in book:
                    print(book)
        elif choice == 3:
            print("Displaying all books...")
            for i in range(len(bookList)):
                print("bookList[i]")
        elif choice == 4:
            print("Quitting Program")
    print("Program Terminated!")

    # Saving to Txtfile



if __name__ == "__main__":
    main()


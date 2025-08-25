#Class 1 : Book
class Book:
    def __init__(self,title,author):
        #when we create a class book we start as:
        self.title = title      #Name of the book
        self.author = author    #Who wrote the book?
        self.is_available = True  #Is it available in the library, We Start as 'Yes'

    def __str__(self):
        #This tells python how to print!
        status = "Available" if self.is_available else "Not Available"
        return f"-{self.title} by {self.author} ({status})"
    
    def mark_borrowed(self):
        #When someone Borrowed/Takes the Book, It will Automatically mark 'Not Available'!
        self.is_available = False
    
    def mark_returned(self):
        #When someone returns the Book, It will mark it as 'Available'
        self.is_available = True

#Class 2: User(a Person who uses the library) 
class User:
    def __init__(self,name):
        #When we create a new User we name them
        self.name = name   #Name of the Person
        self.borrowed_books = [] #Empty list to track their books

    def borrow_book(self,book):
        #This is like "checking out" a book
        if book.is_available: #Is book on the shelf
            book.mark_borrowed()  #Mark it as taken
            self.borrowed_books.append(book)  #Add to their list
            print(f"{self.name} borrowed '{book.title}'")
        else:
            print(f"Sorry'{book.title}' is not Available" )

    def return_book(self,book):
        #This is like 'Returning' a book
        if book in self.borrowed_books:     #Do they actually have this book
            book.mark_returned()         #Mark it as 'Returned'
            self.borrowed_books.remove(book)  #remove it from the list
            print(f"{self.name} has returned {book.title}")
        else:
            print(f"{self.name} doesnt have {book.title}")

    def show_borrowed_books(self):
        #This shows what books this person currently has
        if self.borrowed_books:
            print(f"{self.name} has borrowed")
            for book in self.borrowed_books:
                print(f"-{book.title} by {book.author}")
        else:
            print(f"{self.name} hasn't borrowed any books")
            
#class 3: Library(The Actual Library Building)
class Library:
    #When we create a Library, it starts with
    def __init__(self):
        self.books = []  #Empty list of books

    def add_book(self,book):
        #add a new in a Library collection
        self.books.append(book)
        print(f"Book {book.title} added to the Library Collection")

    def show_available_books(self):
        #Show available books in the library
        print(f"\n Available Books")
        available = [book for book in self.books if book.is_available]
        if available:
            for book in available:
                print(f"{book.title} by {book.author}")
        else:
            print("No Books Available Right Now")

if __name__ == "__main__":
    print(" Welcome to Our Library System! \n")
    
    # Create a library
    my_library = Library()
    
    # Create some books
    book1 = Book("Harry Potter", "J.K. Rowling")
    book2 = Book("The Hobbit", "J.R.R. Tolkien")
    book3 = Book("Python for Kids", "Jason Briggs")
    
    # Add books to library
    my_library.add_book(book1)
    my_library.add_book(book2)
    my_library.add_book(book3)
    
    # Create a user
    alice = User("Alice")
    
    # Show available books
    my_library.show_available_books()
    
    # Alice borrows a book
    print("\n--- Alice wants to borrow Harry Potter ---")
    alice.borrow_book(book1)
    
    # Show what Alice has borrowed
    print("\n--- What Alice has borrowed ---")
    alice.show_borrowed_books()
    
    # Show available books now
    my_library.show_available_books()
    
    # Alice returns the book
    print("\n--- Alice returns Harry Potter ---")
    alice.return_book(book1)
    
    # Show available books again
    my_library.show_available_books()

    
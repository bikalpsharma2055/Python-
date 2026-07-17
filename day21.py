class Book:
    def __init__(self, name, author, price):
        self.name = name
        self.author = author
        self.price = price

class Ebook(Book):
    def __init__(self, name, author, price, size):
        super().__init__(name, author, price)
        self.size = size

class LMS:
    def __init__(self, name, address):
        self.name = name
        self.address = address
        self.books = []
    
    def add_book(self, book):
        self.books.append(book)
        print(f"{book.name} Added successfully...")
        
    def remove_book(self):
        book_name = input("ENter book name to remove: ")
        found = False
        for book in self.books:
            if book.name == book_name:
                y_n = input("Book found. Are you sure to remove this book?(y/n): ")
                found = True
                if y_n == 'y':
                    self.books.remove(book)
                    print(f"{book_name} removed successfully...")
                elif y_n == 'n':
                    pass
                else:
                    print("Invalid input")
        if not found:
            print("Book Not found")
                    
    def search_book(self):
        book_name = input("ENter book name to search: ")
        found = False
        for book in self.books:
            if book.name == book_name:
                index = self.books.index(book)
                print(f"Book found at index {index}")
                found = True
        if not found:
            print("Book not found")
            
    def view_books(self):
        for book in self.books:
            print(f"Name = {book.name}")
            print(f"Author = {book.author}")
            print(f"Price = {book.price}")
            if "Ebook" in str(book):
                print(f"Size = {book.size}")
            print()
        
        

                
            
    
lms = []

def operation(method):
    if method == 'create':
        name = input("Name of LMS: ")
        address = input("Address of LMS: ")
        lib = LMS(name, address)
        lms.append(lib)
        print(f"{lib.name} LMS created")
    else:
        lms_name = input("ENter the name to visit LMS: ")
        is_visited = False
        for lib_lms in lms:
            if lib_lms.name == lms_name:
                print(f"{lib_lms.name} Visited.")
                is_visited = True
                while True:
                    choice = input("ENter 1 to add book, 2 to remove book, 3 to search book, 4 to display books, 5 to exit: ")
                    match choice:
                        case '1':
                            type = input("ENter p for physical, o for online type of book(p/o): ")
                            name = input("ENter name of book: ")
                            author = input("ENter author of book: ")
                            price = input("ENter price of book: ")
                            if type == 'p':
                                pbook = Book(name, author, price)
                                lib_lms.add_book(pbook)
                            elif type == 'o':
                                size = input("ENter size of the book: ")
                                ebook = Ebook(name, author, price, size)
                                lib_lms.add_book(ebook)
                            else:
                                print("Invalid Input")
                        case '2':
                            lib_lms.remove_book()
                        case '3':
                            lib_lms.search_book()
                        case '4':
                            lib_lms.view_books()
                        case '5':
                            print("Exiting")
                            break
                        case _:
                            print("Invalid Input")
                                            
                                            
                            if not is_visited:
                                print("LMS not found")

while True:
    choice = input("ENter 1 to create, 2 to visit the LMS, 3 for exit: ")
    match choice:
        case '1':
            operation('create')
        case '2':
            operation('visit')
        case '3':
            print("Thank you")
            break
        case _:
            print("Invalid Input")
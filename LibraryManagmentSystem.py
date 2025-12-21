class Library:

    # Constructor to initialize the library
    # Doesn't take any parameters
    def __init__(self):
        # total copies the library owns for each 
        # It contains title as key and quantity as value
        self.total_books = {}

        # how many copies are currently borrowed for each title
        self.borrowed_books = {}

    # Method to add books to the library
    def add_book(self, title, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        self.total_books[title] = self.total_books.get(title, 0) + quantity

        # make sure the title exists in borrowed_books too (optional but tidy)
        # set default add the title with 0 borrowed if not present and does nothing if already present
        self.borrowed_books.setdefault(title, 0)

    # Method to borrow books from the library
    def borrow_book(self, title, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        if title not in self.total_books:
            print(f"'{title}' is not in the library.")
            return False

        # Check available copies
        available = self.available_copies(title)
        if quantity > available:
            print(f"Not enough copies of '{title}'. Available: {available}")
            return False

        self.borrowed_books[title] = self.borrowed_books.get(title, 0) + quantity
        return True

    # Method to check available copies of a book
    def available_copies(self, title):
        total = self.total_books.get(title, 0)
        borrowed = self.borrowed_books.get(title, 0)
        return total - borrowed

    # Method to return books to the library
    def return_book(self, title, quantity=1):
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")

        # Check if the book exists in the library
        if title not in self.total_books:
            print(f"'{title}' is not in the library.")
            return False
        
        # Check if the user is trying to return more than borrowed
        borrowed = self.borrowed_books.get(title, 0)
        if quantity > borrowed:
            print(f"Cannot return {quantity}. Borrowed copies of '{title}': {borrowed}")
            return False


        self.borrowed_books[title] -= quantity
        return True

    # Method to display the status of a book
    def status(self, title):
        total = self.total_books.get(title, 0)
        borrowed = self.borrowed_books.get(title, 0)
        available = total - borrowed
        print(f"{title} -> Total: {total}, Borrowed: {borrowed}, Available: {available}")

    # Method to show summary of all books
    def show_all(self):
        print("=== Library Summary ===")
        for title in self.total_books:
            self.status(title)


lib = Library()

lib.add_book("Clean Code", 3)
lib.add_book("Harry Potter", 5)

lib.show_all()            # Summary of all books in the library

lib.borrow_book("Clean Code", 2)
lib.borrow_book("Harry Potter", 1)

lib.show_all()            # Summary after borrowing

lib.return_book("Clean Code", 1)
lib.return_book("Harry Potter", 1)

lib.show_all()           

class Library:
    def __init__(self, book_name, author):
        self.book_name = book_name
        self.author = author
        self.is_available = True

    def check_out(self):
        if self.is_available:
            self.is_available = False
            print(f"You checked out {self.book_name}")
        else:
            print(f"{self.book_name} is already checked out")

    def return_book(self):
        self.is_available = True
        print(f"You returned {self.book_name}")

    def display_status(self):
        status = "Available" if self.is_available else "Checked out"
        print(f"Book: {self.book_name} | Author: {self.author} | Status: {status}")

book1 = Library("The Alchemist", "Paulo Coelho")
book1.display_status()
book1.check_out()
book1.display_status()
book1.return_book()
book1.display_status()
"""
This module implements the member class that contains the user information and the books he borrows
The class has 3 attributes "user_name", "user_email" and finally a list of books that the user have borrowed
The class also has to methods "borrow and "return"
"""
class Member():
    def __intit__(self, name, email, books=[]):
        self.user_name = name
        self.user_email = email
        self._books = books
    
    def _search_for_book(self, book_id):
        for book in self._books:
            if book.id == book_id:
                return book
            
        return None   
            
    def return_book(self, book_id):
        book = self._search_for_book(book_id)
        if book == None:
            print("Couldn't find book")
        
        else:
            self._books.remove(book)
            print(f"{book.name} was returned")
    
    def borrow_book(self, book):
        self._books.append(book)
        print(f"{book.name} was borrowed")
    
    
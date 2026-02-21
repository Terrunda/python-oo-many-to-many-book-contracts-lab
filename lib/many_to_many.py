class Author:
    # Class attribute to store all instances
    all = []

    def __init__(self, name):
        if isinstance(name, str):
            self.name = name
            # Automatically track the instance
            Author.all.append(self)
        else:
            raise Exception("Name must be a string.")

    def contracts(self):
        """Returns a list of all Contract instances associated with this author."""
        return [c for c in Contract.all if c.author == self]

    def books(self):
        """Returns a list of unique Book instances associated wipith this author via contracts."""
        return list(set([c.book for c in self.contracts()]))

    def sign_contract(self, book, date, royalties):
        """Creates, saves, and returns a new Contract instance."""
        new_contract = Contract(self, book, date, royalties)
        return new_contract

    def total_royalties(self):
        """Calculates the sum of royalties across all of the author's contracts."""
        return sum([c.royalties for c in self.contracts()])


class Book:
    all = []

    def __init__(self, title):
        self.title = title
        Book.all.append(self)
    
    def contracts(self):
        """Returns a list of all Contract instances associated with this book."""
        # We assume the Contract class has an 'all' attribute and a 'book' property
        return [c for c in Contract.all if c.book == self]

    def authors(self):
        """Returns a list of unique Author instances associated with this book via contracts."""
        # We pull the author from each contract found in the method above
        return list(set([c.author for c in self.contracts()]))

    


class Contract:
    # Class attribute to store all instances
    all = []

    def __init__(self, author, book, date, royalties):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        
        # Add instance to class list
        Contract.all.append(self)

    # --- Properties & Validation ---

    @property
    def author(self):
        return self._author

    @author.setter
    def author(self, value):
        if isinstance(value, Author):
            self._author = value
        else:
            raise Exception("Author must be an instance of the Author class.")

    @property
    def book(self):
        return self._book

    @book.setter
    def book(self, value):
        if isinstance(value, Book):
            self._book = value
        else:
            raise Exception("Book must be an instance of the Book class.")

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        if isinstance(value, str):
            self._date = value
        else:
            raise Exception("Date must be a string.")

    @property
    def royalties(self):
        return self._royalties

    @royalties.setter
    def royalties(self, value):
        if isinstance(value, int):
            self._royalties = value
        else:
            raise Exception("Royalties must be an integer.")

    # --- Class Methods ---

    @classmethod
    def contracts_by_date(cls, date_str):
        """Returns a list of contracts matching the provided date string."""
        return [c for c in cls.all if c.date == date_str]
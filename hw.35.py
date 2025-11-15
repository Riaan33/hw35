class Book:
    def __init__(self,name,author,price,year):
        self.book_name=name
        self.book_author=author
        self.book_price=price
        self.book_year=year

    def add_book(self):
        print(" Book name: "+self.book_name)
        print("Who made the book: "+self.book_author)
        print("How much the book is: "+str(self.book_price))
        print("What year was the book made: "+str(self.book_year))
        print()

book1=Book("Wonder","R.J.Palacio",24.99,2012)
book1.add_book()

book2=Book("Dragon Masters","Tracy,West",2.99,2014)
book2.add_book()
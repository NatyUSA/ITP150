"""
OOP LAB — PYTHON
================

This lab introduces students to object-oriented programming concepts in Python.
Follow each step, read the instructions, and write your code where indicated.
Run the file after each step to test your work.
"""


# ---------------------------------------------------------
# STEP 1 — Creating a Basic Class
# ---------------------------------------------------------
# 1. Create a class named `Book`.
# 2. Give it two attributes: `title` and `author`.
# 3. Add an __init__ method that sets these attributes.
# 4. Run the test code to Create one Book object and print its title and author.

# Write your code below:
class Book:
    title= None
    author= None
    year = None

    def __init__(self,t,a,y= None):
        self.title= t
        self.author= a
        self.year = y

    def describe(self):
        if self.year != None:
            print(self.title.upper(), "by", self.author.upper(), "released in", self.year)
        else:
         print(self.title.upper(), "by", self.author.upper())

    def __str__(self):
       return "Book Object: " + self.title
    
    
# TEST CODE — UNCOMMENT AFTER COMPLETING STEP 1:
# EXPECTED OUTPUT: Dune Frank Herbert

my_book = Book("Dune", "Frank Herbert")
print(my_book.title, my_book.author)

# ---------------------------------------------------------
# STEP 2 — Adding Methods
# ---------------------------------------------------------
# 1. Add a method to your Book class called `describe`
#    that prints: "TITLE by AUTHOR".
# 2. Run the Test Code to Call this method on your Book object.

# Add your describe method to the book class in STEP 1, hint it should look like this:

# TEST CODE — UNCOMMENT AFTER COMPLETING STEP 2:
# EXPECTED OUTPUT: DUNE by FRANK HERBERT

my_book.describe()

# ---------------------------------------------------------
# STEP 3 — Adding Default Values and Optional Arguments
# ---------------------------------------------------------
# 1. Modify the Book class so it also has a `year` attribute.
# 2. Make `year` optional in __init__, defaulting to None.
# 3. Update the describe method to also print the year if provided.
# 4. Run the test code to describe a book

# Update your Book class in Step 1 to complete the above specs:


# TEST CODE — UNCOMMENT AFTER COMPLETING STEP 3:
# EXPECTED OUTPUT: 1984 by GEORGE ORWELL released in 1949

my_book2 = Book("1984", "George Orwell", 1949)
my_book2.describe()


# ---------------------------------------------------------
# STEP 4 — Creating a Class with Behavior
# ---------------------------------------------------------
# 1. Create a class named `Library`.
# 2. The library should hold a list of books.
# 3. Add methods:
#       - add_book(book)
#       - list_books() → prints all book descriptions
# 4. Run the test code to Create a Library object and add multiple Book objects to it.

# Write your Library class below:
class Library:
   books = []

   def __init__(self):
      self.books = []

   def add_book(self, x): 
      self.books.append(x)

   def list_books(self):
      for b in self.books:
         b.describe()

   def search (self, author): # I used AI to resolved it.
      search = []
      for x in self.books:
         if author.lower() in x.author.lower():
            search.append(x.title)

      return  search  

         

# TEST CODE — UNCOMMENT AFTER COMPLETING STEP 4:
# EXPECTED OUTPUT: DUNE by FRANK HERBERT
#                  1984 by GEORGE ORWELL released in 1949
#                  THE LORD OF THE RINGS by JRR TOLKEIN released in 1954
#                  FOUNDATION by ISAAC ASIMOV released in 1951

library = Library()
library.add_book(Book("The Lord of the Rings", "JRR Tolkein", 1954))
library.add_book(Book("Foundation", "Isaac Asimov", 1951))
library.list_books()


# ---------------------------------------------------------
# STEP 5 — Using Inheritance
# ---------------------------------------------------------
# 1. Create a subclass of Book called `EBook`.
# 2. Add a new optional attribute: `file_size` (in MB).
# 3. Rewrite the describe method in eBook to include file size.
# 4. Run the test code to add an EBook to your Library and test list_books().

# Write your EBook class below:
# class EBook(Book):
class EBook(Book):
   file_size= None

   def __init__(self, t, a, y = None, fs = None ):
      super().__init__(t, a, y)
      self.file_size = fs
      return
   
   def describe(self):
       if self.file_size != None:
          print(self.title.upper(), "by", self.author.upper(), "released in", self.year)
       else:
          print(self.title.upper(), "by", self.author.upper())
          
            


# TEST CODE — UNCOMMENT AFTER COMPLETING STEP 5:
# EXPECTED OUTPUT: FOUNDATION by ISAAC ASIMOV released in 1951
#                  THE LORD OF THE RINGS by JRR TOLKEIN released in 1954
#                  FOUNDATION by ISAAC ASIMOV released in 1951
#                  NEUROMANCER by WILLIAM GIBSON released in 1984 with size 1.2

ebook = EBook("Neuromancer", "William Gibson", 1984, 1.2)
library.add_book(ebook)
library.list_books()



# ---------------------------------------------------------
# STEP 6 — Magic Methods (__str__)
# ---------------------------------------------------------
# 1. Give Book a __str__ method returning a readable string.
#    The __str__ method should print Book Object: Title
# 2. Run the test code to print your eBook

# Example:
# print(book)

# Add your __str_ class to the Book in Step 1

# TEST CODE — UNCOMMENT AFTER COMPLETING STEP 6:
# EXPECTED OUTPUT: Book Object: Neuromancer

print(ebook)


# ---------------------------------------------------------
# STEP 7 — Bonus Challenge (Optional)
# ---------------------------------------------------------
# 1. Add a method to search for books by author.
#    The method should return a list of titles written by the author
# 2. Run the test code

# Example:
# books = library.search("Asimov")

# TEST CODE — UNCOMMENT AFTER COMPLETING STEP 7:
# EXPECTED OUTPUT: ["Foundation", "I, Robot"]

# i_robot = Book("I, Robot", "Isaac Asimov")
# library.add_book(i_robot)
# books = library.search("Asimov")
# print("Search results:", books)



# ---------------------------------------------------------
# END OF LAB
# ---------------------------------------------------------
# Run the file frequently to test your work.
# Add prints or test code at the bottom as needed.

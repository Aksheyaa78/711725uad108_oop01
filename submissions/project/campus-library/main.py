from book import Book
from member import Member

fluent = Book("Fluent Python", "Luciano Ramalho", 2)
print(fluent.describe())
fluent.borrow()
print(fluent.describe())

asha = Member("Asha", 2)
print(f"{asha.name} can borrow {asha.max_books} books")

automate = Book.from_line("Automate the Boring Stuff;Al Sweigart;1")
print(automate.describe())
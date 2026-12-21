
from models import Book, Magazine, DVD, Member, LibraryItem


# Create library items
book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Today", 2, 45)
dvd = DVD("Python Tutorial", 3, 120)


# Create members
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)


# 1. Borrowing an item
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())

    bob.borrow(book)

except ValueError as e:
    print("Could not borrow:", e)


# 2. Borrowing limit demonstration
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())

    bob.borrow(dvd)

except ValueError as e:
    print("Could not borrow:", e)


# 3. Returning an item that was not borrowed
try:
    bob.return_item(book)

except ValueError as e:
    print("Could not return:", e)


# 4. Return an item with a late fee
try:
    fee = alice.return_item(book, days_late=3)
    print("Alice returned:", book.title)
    print("Late fee: Rs", fee)

except ValueError as e:
    print("Could not return:", e)


# 5. Polymorphism demonstration
items = [book, magazine, dvd]

print("\nLate fee calculation:")

for item in items:
    print(
        item.describe(),
        "-> late fee for 3 days: Rs",
        item.late_fee(3)
    )


# 6. Encapsulation demonstration
print("\nAvailability:", book.is_available())

try:
    print(book.__available)

except AttributeError as e:
    print("Private attribute access failed:", e)


# 7. Borrowed titles
print("\nAlice's borrowed items:", alice.borrowed_titles())


# 8. Class attribute demonstration
print("\nTotal items created:", LibraryItem.total_items)

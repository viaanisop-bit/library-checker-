import sys

books = ["Python Basics", "Data Science", "Harry Potter", "The Alchemist"]
copies = [3, 0, 5, 2]
late_fees = [10, 20, 15, 5]


def is_available(book):
    """book is a (name, copies) pair."""
    return book[1] > 0


def add_extra_fee(fee):
    return fee + 5


# Pair book names with copy counts
library = dict(zip(books, copies))

# Filter the available books
available = list(filter(is_available, library.items()))
print("Available books:")
for name, count in available:
    print(f"  {name}: {count} copies")

# Update late fees using map()
new_fees = list(map(add_extra_fee, late_fees))

# Combine names and updated fees using zip()
print("\nUpdated late fees:")
for name, fee in zip(books, new_fees):
    print(f"  {name}: Rs. {fee}")

# Stop early if the chosen book is unavailable
choice = input("\nEnter a book name: ").strip()
if library.get(choice, 0) == 0:
    print(f"Sorry, '{choice}' is unavailable. Stopping the program.")
    sys.exit()

print(f"'{choice}' is available. You can borrow it!")

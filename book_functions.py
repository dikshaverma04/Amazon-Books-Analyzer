import pandas as pd

books = pd.read_csv("books.csv")

def display_books():
    print(books)

def search_book():
    name = input("Enter book name: ")

    if not name.strip():
        print("Please enter a book name!")
        return

    result = books[books["Book"].str.lower() == name.strip().lower()]

    if not result.empty:
        print("\nBook Found!")
        print(result)
    else:
        print("Book not found!")

def highest_rated():
    book = books.loc[books["Rating"].idxmax()]
    print(book)


def lowest_rated():
    book = books.loc[books["Rating"].idxmin()]
    print(book)


def expensive_book():
    book = books.loc[books["Price"].idxmax()]
    print(book)


def average_rating():
    print("Average Rating:", round(books["Rating"].mean(), 2))


def sort_books():
    sorted_books = books.sort_values(by="Price", ascending=False)
    print("\nBooks sorted by price (High to Low):")
    print(sorted_books)


def filter_books():
    filtered_books = books[books["Rating"] > 4.5]
    print("\nBooks with ratings above 4.5:")
    print(filtered_books)


def price_filter():
    try:
        minimum = float(input("Enter minimum price: "))
        maximum = float(input("Enter maximum price: "))

        if minimum > maximum:
            print("Minimum price cannot be greater than maximum price!")
            return

        filtered = books[
            (books["Price"] >= minimum) &
            (books["Price"] <= maximum)
        ]

        if not filtered.empty:
            print("\nBooks in your price range:")
            print(filtered)
        else:
            print("No books found in this price range.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")

def export_books():
    books.to_csv("book_report.csv", index=False)
    print("Book report exported successfully!")



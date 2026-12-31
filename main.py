from book_functions import (
    display_books,
    search_book,
    highest_rated,
    lowest_rated,
    expensive_book,
    average_rating,
    sort_books,
    filter_books,
    price_filter,
    export_books
)

from graph_functions import ratings_graph, prices_graph


# Main menu
while True:

    print("\n===== AMAZON BOOKS ANALYZER =====")
    print("1. Display all books")
    print("2. Search for a book")
    print("3. Find highest-rated book")
    print("4. Find lowest-rated book")
    print("5. Find most expensive book")
    print("6. Calculate average rating")
    print("7. Display ratings graph")
    print("8. Display prices graph")
    print("9. Exit")
    print("10. Sort books by price")
    print("11. Filter highly rated books")
    print("12. Filter books by price range")
    print("13. Export book report")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        display_books()

    elif choice == "2":
        search_book()

    elif choice == "3":
        highest_rated()

    elif choice == "4":
        lowest_rated()

    elif choice == "5":
        expensive_book()

    elif choice == "6":
        average_rating()

    elif choice == "7":
        ratings_graph()

    elif choice == "8":
        prices_graph()

    elif choice == "9":
        print("Thank you for using Amazon Books Analyzer!")
        break

    elif choice == "10":
        sort_books()

    elif choice == "11":
        filter_books()

    elif choice == "12":
        price_filter()

    elif choice == "13":
        export_books()

    else:
        print("Invalid choice! Please try again.")




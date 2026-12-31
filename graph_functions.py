import pandas as pd
import matplotlib.pyplot as plt

books = pd.read_csv("books.csv")


def ratings_graph():
    plt.figure(figsize=(10, 5))
    plt.bar(books["Book"], books["Rating"])
    plt.xlabel("Book Names")
    plt.ylabel("Ratings")
    plt.title("Amazon Books Ratings")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def prices_graph():
    plt.figure(figsize=(10, 5))
    plt.bar(books["Book"], books["Price"])
    plt.xlabel("Book Names")
    plt.ylabel("Price (₹)")
    plt.title("Amazon Books Prices")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
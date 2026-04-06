import csv

#задание 1
def get_books(filename):
    with open(filename, encoding='utf-8', newline='') as f:
        reader = csv.reader(f, delimiter='|')
        next(reader)

        return list(map(
            lambda row: [row[0], row[1], row[2], int(row[3]), float(row[4])],
            reader
        ))

#задание 2
def filtered_books(books, text):
    pattern = text.lower()

    return list(map(
        lambda book: [book[0], f'{book[1]}, {book[2]}', book[3], book[4]],
        filter(lambda book: pattern in book[1].lower(), books)
    ))

#задание3
def get_total_cost(books):
    return list(map(
        lambda book: (book[0], book[2] * book[3]),
        books
    ))

#тест работы

books = get_books("books.csv")
print("задание 1:")
print(books)

python_books = filtered_books(books, "python")
print("задание 2:")
print(python_books)

total_cost = get_total_cost(python_books)
print("задание 3:")
print(total_cost)
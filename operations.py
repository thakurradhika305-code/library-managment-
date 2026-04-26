import datetime
from data import books, issued_books


def add_books():
    book_id = input("Enter book id: ")
    name = input("Enter book name: ")

    books[book_id] = {"title": name, "available": True}
    print("Book added successfully")


def show_books():
    if len(books) == 0:
        print("No books available")
    else:
        print("Available books:")
        for book_id, info in books.items():
            status = "Available" if info["available"] else "Issued"
            print("Book id:", book_id, "Title:", info["title"], "Status:", status)


def calculate_fine(days_late):
    fine = 0
    base = 10
    week = 1

    while days_late > 0:
        for i in range(7):
            if days_late <= 0:
                break
            fine = fine + base * week
            days_late -= 1
        week += 1

    return fine


def issue_books():
    book_id = input("Enter book id: ")

    if book_id in books and books[book_id]["available"]:
        student = input("Enter student name: ")
        days = int(input("Enter number of days: "))

        issue_date = datetime.date.today()
        return_date = issue_date + datetime.timedelta(days=days)

        issued_books[book_id] = {
            "student": student,
            "issue_date": issue_date,
            "return_date": return_date
        }

        books[book_id]["available"] = False

        print("Book issued successfully")
        print("Return date:", return_date)
        print("Fine policy applies after due date")
    else:
        print("Book not available or invalid id")


def return_books():
    book_id = input("Enter book id: ")

    if book_id in issued_books:
        today = datetime.date.today()
        record = issued_books[book_id]

        due_date = record["return_date"]
        delay = (today - due_date).days

        print("Returning book")
        print("Student:", record["student"])
        print("Due date:", due_date)
        print("Return date:", today)

        if delay > 0:
            fine = calculate_fine(delay)
            print("Late by", delay, "days")
            print("Fine to pay:", fine)
        else:
            print("Returned on time")

        books[book_id]["available"] = True
        del issued_books[book_id]
    else:
        print("Invalid book id")
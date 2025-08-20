import tkinter as tk
from tkinter import messagebox
import pyodbc

# Database connection
conn = pyodbc.connect(
    'DRIVER={SQL Server};'
    'SERVER=sara;'
    'DATABASE=LibraryManagement;'
    'Trusted_Connection=yes;'
)
cursor = conn.cursor()

# Functions
def login():
    username = user_entry.get()
    password = pass_entry.get()
    if username == "admin" and password == "admin@123":
        show_main_menu()
    else:
        messagebox.showerror("Error", "Invalid Credentials!")

def show_main_menu():
    login_frame.pack_forget()
    main_menu.pack()

def show_books_page():
    main_menu.pack_forget()
    books_frame.pack()

def show_members_page():
    main_menu.pack_forget()
    members_frame.pack()

def show_transactions_page():
    main_menu.pack_forget()
    transactions_frame.pack()

def back_to_main():
    books_frame.pack_forget()
    members_frame.pack_forget()
    transactions_frame.pack_forget()
    main_menu.pack()

def add_book():
    title = book_title_entry.get()
    author = book_author_entry.get()
    isbn = book_isbn_entry.get()
    year = book_year_entry.get()
    genre = book_genre_entry.get()
    quantity = book_quantity_entry.get()

    if not title or not isbn or not year or not quantity:
        messagebox.showerror("Error", "Required fields missing")
        return

    cursor.execute("INSERT INTO Books (Title, Author, ISBN, PublishedYear, Genre, Quantity) VALUES (?, ?, ?, ?, ?, ?)",
                   (title, author, isbn, int(year), genre, int(quantity)))
    conn.commit()
    messagebox.showinfo("Success", "Book added")

def add_member():
    name = member_name_entry.get()
    email = member_email_entry.get()
    phone = member_phone_entry.get()
    address = member_address_entry.get()

    if not name or not email or not phone:
        messagebox.showerror("Error", "Required fields missing")
        return

    cursor.execute("INSERT INTO Members (Name, Email, Phone, Address, JoinDate) VALUES (?, ?, ?, ?, GETDATE())",
                   (name, email, phone, address))
    conn.commit()
    messagebox.showinfo("Success", "Member added")

def add_transaction():
    member_id = trans_member_id_entry.get()
    book_id = trans_book_id_entry.get()
    status = status_var.get()

    if not member_id or not book_id:
        messagebox.showerror("Error", "Required fields missing")
        return

    cursor.execute("SELECT COUNT(*) FROM Members WHERE MemberID = ?", (member_id,))
    if cursor.fetchone()[0] == 0:
        messagebox.showerror("Error", "Invalid Member ID")
        return

    cursor.execute("SELECT COUNT(*) FROM Books WHERE BookID = ?", (book_id,))
    if cursor.fetchone()[0] == 0:
        messagebox.showerror("Error", "Invalid Book ID")
        return

    if status == "Returned":
        cursor.execute("INSERT INTO Transactions (MemberID, BookID, Status, ReturnDate) VALUES (?, ?, ?, GETDATE())",
                       (member_id, book_id, status))
    else:
        cursor.execute("INSERT INTO Transactions (MemberID, BookID, Status) VALUES (?, ?, ?)",
                       (member_id, book_id, status))
    conn.commit()
    messagebox.showinfo("Success", f"Transaction '{status}' recorded")

# GUI Setup
root = tk.Tk()
root.title("Library Management")
root.geometry("500x400")

# Login Frame
login_frame = tk.Frame(root)
tk.Label(login_frame, text="Username").pack()
user_entry = tk.Entry(login_frame)
user_entry.pack()
tk.Label(login_frame, text="Password").pack()
pass_entry = tk.Entry(login_frame, show="*")
pass_entry.pack()
tk.Button(login_frame, text="Login", command=login).pack(pady=10)
login_frame.pack()

# Main Menu
main_menu = tk.Frame(root)
tk.Button(main_menu, text="Manage Books", command=show_books_page).pack(pady=5)
tk.Button(main_menu, text="Manage Members", command=show_members_page).pack(pady=5)
tk.Button(main_menu, text="Manage Transactions", command=show_transactions_page).pack(pady=5)

# Books Frame
books_frame = tk.Frame(root)
tk.Label(books_frame, text="Title").pack()
book_title_entry = tk.Entry(books_frame)
book_title_entry.pack()
tk.Label(books_frame, text="Author").pack()
book_author_entry = tk.Entry(books_frame)
book_author_entry.pack()
tk.Label(books_frame, text="ISBN").pack()
book_isbn_entry = tk.Entry(books_frame)
book_isbn_entry.pack()
tk.Label(books_frame, text="Year").pack()
book_year_entry = tk.Entry(books_frame)
book_year_entry.pack()
tk.Label(books_frame, text="Genre").pack()
book_genre_entry = tk.Entry(books_frame)
book_genre_entry.pack()
tk.Label(books_frame, text="Quantity").pack()
book_quantity_entry = tk.Entry(books_frame)
book_quantity_entry.pack()
tk.Button(books_frame, text="Add Book", command=add_book).pack(pady=5)
tk.Button(books_frame, text="Back", command=back_to_main).pack(pady=5)

# Members Frame
members_frame = tk.Frame(root)
tk.Label(members_frame, text="Name").pack()
member_name_entry = tk.Entry(members_frame)
member_name_entry.pack()
tk.Label(members_frame, text="Email").pack()
member_email_entry = tk.Entry(members_frame)
member_email_entry.pack()
tk.Label(members_frame, text="Phone").pack()
member_phone_entry = tk.Entry(members_frame)
member_phone_entry.pack()
tk.Label(members_frame, text="Address").pack()
member_address_entry = tk.Entry(members_frame)
member_address_entry.pack()
tk.Button(members_frame, text="Add Member", command=add_member).pack(pady=5)
tk.Button(members_frame, text="Back", command=back_to_main).pack(pady=5)

# Transactions Frame
transactions_frame = tk.Frame(root)
tk.Label(transactions_frame, text="Member ID").pack()
trans_member_id_entry = tk.Entry(transactions_frame)
trans_member_id_entry.pack()
tk.Label(transactions_frame, text="Book ID").pack()
trans_book_id_entry = tk.Entry(transactions_frame)
trans_book_id_entry.pack()
tk.Label(transactions_frame, text="Status").pack()
status_var = tk.StringVar()
status_var.set("Borrowed")
tk.OptionMenu(transactions_frame, status_var, "Borrowed", "Returned").pack()
tk.Button(transactions_frame, text="Submit", command=add_transaction).pack(pady=5)
tk.Button(transactions_frame, text="Back", command=back_to_main).pack(pady=5)

# Run
root.mainloop()

import tkinter as tk
from tkinter import messagebox
import pyodbc

# Database Connection (update server name if needed)
conn = pyodbc.connect(
    'DRIVER={SQL Server};'
    'SERVER=sara;'
    'DATABASE=LibraryManagement;'
    'Trusted_Connection=yes;'
)
cursor = conn.cursor()

# Login function
def login():
    username = user_entry.get()
    password = pass_entry.get()
    if username == "admin" and password == "admin@123":
        messagebox.showinfo("Login Successful", "Welcome, Admin!")
        show_main_menu()
    else:
        messagebox.showerror("Error", "Invalid Credentials!")

# Page navigation
def show_main_menu():
    login_frame.pack_forget()
    main_menu.pack(pady=20)

def show_books_page():
    main_menu.pack_forget()
    books_frame.pack(pady=20)

def show_members_page():
    main_menu.pack_forget()
    members_frame.pack(pady=20)

def show_transactions_page():
    main_menu.pack_forget()
    transactions_frame.pack(pady=20)

def back_to_main():
    books_frame.pack_forget()
    members_frame.pack_forget()
    transactions_frame.pack_forget()
    main_menu.pack(pady=20)

# Add book function
def add_book():
    title = book_title_entry.get()
    author = book_author_entry.get()
    isbn = book_isbn_entry.get()
    year = book_year_entry.get()
    genre = book_genre_entry.get()
    quantity = book_quantity_entry.get()

    if not title or not isbn or not year or not quantity:
        messagebox.showerror("Error", "All fields are required!")
        return

    cursor.execute("INSERT INTO Books (Title, Author, ISBN, PublishedYear, Genre, Quantity) VALUES (?, ?, ?, ?, ?, ?)",
                   (title, author, isbn, int(year), genre, int(quantity)))
    conn.commit()
    messagebox.showinfo("Success", "Book added successfully!")

# Add member function
def add_member():
    name = member_name_entry.get()
    email = member_email_entry.get()
    phone = member_phone_entry.get()
    address = member_address_entry.get()

    if not name or not email or not phone:
        messagebox.showerror("Error", "Name, Email, and Phone are required!")
        return

    cursor.execute("INSERT INTO Members (Name, Email, Phone, Address, JoinDate) VALUES (?, ?, ?, ?, GETDATE())",
                   (name, email, phone, address))
    conn.commit()
    messagebox.showinfo("Success", "Member added successfully!")

# Add transaction function
def add_transaction():
    member_id = trans_member_id_entry.get()
    book_id = trans_book_id_entry.get()
    status = status_var.get()

    if not member_id or not book_id:
        messagebox.showerror("Error", "Member ID and Book ID are required!")
        return

    try:
        # Check if Member exists
        cursor.execute("SELECT COUNT(*) FROM Members WHERE MemberID = ?", (member_id,))
        if cursor.fetchone()[0] == 0:
            messagebox.showerror("Error", f"Member ID {member_id} does not exist!")
            return

        # Check if Book exists
        cursor.execute("SELECT COUNT(*) FROM Books WHERE BookID = ?", (book_id,))
        if cursor.fetchone()[0] == 0:
            messagebox.showerror("Error", f"Book ID {book_id} does not exist!")
            return

        # Insert transaction
        if status == "Returned":
            cursor.execute("""
                INSERT INTO Transactions (MemberID, BookID, Status, ReturnDate)
                VALUES (?, ?, ?, GETDATE())
            """, (int(member_id), int(book_id), status))
        else:
            cursor.execute("""
                INSERT INTO Transactions (MemberID, BookID, Status)
                VALUES (?, ?, ?)
            """, (int(member_id), int(book_id), status))

        conn.commit()
        messagebox.showinfo("Success", f"Transaction '{status}' recorded!")
    except Exception as e:
        messagebox.showerror("Database Error", f"Failed to add transaction:\n{e}")



# GUI setup
root = tk.Tk()
root.title("Library Management System")
root.geometry("600x500")
root.configure(bg="#2C3E50")

# Button style
def style_button(btn):
    btn.config(
        bg="#3498DB", fg="white",
        font=("Arial", 12, "bold"),
        padx=10, pady=5
    )

# Login Frame
login_frame = tk.Frame(root, bg="#2C3E50")
tk.Label(login_frame, text="Admin Login", font=("Arial", 18), bg="#2C3E50", fg="white").pack(pady=10)
tk.Label(login_frame, text="Username:", bg="#2C3E50", fg="white").pack()
user_entry = tk.Entry(login_frame)
user_entry.pack(pady=5)
tk.Label(login_frame, text="Password:", bg="#2C3E50", fg="white").pack()
pass_entry = tk.Entry(login_frame, show="*")
pass_entry.pack(pady=5)
login_btn = tk.Button(login_frame, text="Login", command=login)
style_button(login_btn)
login_btn.pack(pady=10)
login_frame.pack()

# Main Menu
main_menu = tk.Frame(root, bg="#2C3E50")
tk.Label(main_menu, text="Library System", font=("Arial", 20), bg="#2C3E50", fg="white").pack(pady=20)
books_btn = tk.Button(main_menu, text="Manage Books", command=show_books_page)
members_btn = tk.Button(main_menu, text="Manage Members", command=show_members_page)
transactions_btn = tk.Button(main_menu, text="Manage Transactions", command=show_transactions_page)

for btn in [books_btn, members_btn, transactions_btn]:
    style_button(btn)
    btn.pack(pady=10)

# Books Frame
books_frame = tk.Frame(root, bg="#2C3E50")
tk.Label(books_frame, text="Books Management", font=("Arial", 16), bg="#2C3E50", fg="white").pack(pady=10)
tk.Label(books_frame, text="Title:", bg="#2C3E50", fg="white").pack()
book_title_entry = tk.Entry(books_frame)
book_title_entry.pack()
tk.Label(books_frame, text="Author:", bg="#2C3E50", fg="white").pack()
book_author_entry = tk.Entry(books_frame)
book_author_entry.pack()
tk.Label(books_frame, text="ISBN:", bg="#2C3E50", fg="white").pack()
book_isbn_entry = tk.Entry(books_frame)
book_isbn_entry.pack()
tk.Label(books_frame, text="Published Year:", bg="#2C3E50", fg="white").pack()
book_year_entry = tk.Entry(books_frame)
book_year_entry.pack()
tk.Label(books_frame, text="Genre:", bg="#2C3E50", fg="white").pack()
book_genre_entry = tk.Entry(books_frame)
book_genre_entry.pack()
tk.Label(books_frame, text="Quantity:", bg="#2C3E50", fg="white").pack()
book_quantity_entry = tk.Entry(books_frame)
book_quantity_entry.pack()
add_book_btn = tk.Button(books_frame, text="Add Book", command=add_book)
style_button(add_book_btn)
add_book_btn.pack(pady=10)
back_btn_books = tk.Button(books_frame, text="Back", command=back_to_main)
style_button(back_btn_books)
back_btn_books.pack(pady=10)

# Members Frame
members_frame = tk.Frame(root, bg="#2C3E50")
tk.Label(members_frame, text="Members Management", font=("Arial", 16), bg="#2C3E50", fg="white").pack(pady=10)
tk.Label(members_frame, text="Name:", bg="#2C3E50", fg="white").pack()
member_name_entry = tk.Entry(members_frame)
member_name_entry.pack()
tk.Label(members_frame, text="Email:", bg="#2C3E50", fg="white").pack()
member_email_entry = tk.Entry(members_frame)
member_email_entry.pack()
tk.Label(members_frame, text="Phone:", bg="#2C3E50", fg="white").pack()
member_phone_entry = tk.Entry(members_frame)
member_phone_entry.pack()
tk.Label(members_frame, text="Address:", bg="#2C3E50", fg="white").pack()
member_address_entry = tk.Entry(members_frame)
member_address_entry.pack()
add_member_btn = tk.Button(members_frame, text="Add Member", command=add_member)
style_button(add_member_btn)
add_member_btn.pack(pady=10)
back_btn_members = tk.Button(members_frame, text="Back", command=back_to_main)
style_button(back_btn_members)
back_btn_members.pack(pady=10)

# Transactions Frame (Updated)
transactions_frame = tk.Frame(root, bg="#2C3E50")
tk.Label(transactions_frame, text="Transactions Management", font=("Arial", 16), bg="#2C3E50", fg="white").pack(pady=10)

tk.Label(transactions_frame, text="Member ID:", bg="#2C3E50", fg="white").pack()
trans_member_id_entry = tk.Entry(transactions_frame)
trans_member_id_entry.pack()

tk.Label(transactions_frame, text="Book ID:", bg="#2C3E50", fg="white").pack()
trans_book_id_entry = tk.Entry(transactions_frame)
trans_book_id_entry.pack()

tk.Label(transactions_frame, text="Status:", bg="#2C3E50", fg="white").pack()
status_var = tk.StringVar()
status_var.set("Borrowed")
status_menu = tk.OptionMenu(transactions_frame, status_var, "Borrowed", "Returned")
status_menu.pack()

add_transaction_btn = tk.Button(transactions_frame, text="Submit Transaction", command=add_transaction)
style_button(add_transaction_btn)
add_transaction_btn.pack(pady=10)

back_btn_transactions = tk.Button(transactions_frame, text="Back", command=back_to_main)
style_button(back_btn_transactions)
back_btn_transactions.pack(pady=10)

# Run the GUI
root.mainloop()

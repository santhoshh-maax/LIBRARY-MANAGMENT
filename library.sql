CREATE DATABASE LibraryManagement;
USE LibraryManagement;

-- Table for storing book details
CREATE TABLE Books (
    BookID INT PRIMARY KEY IDENTITY(1,1),
    Title VARCHAR(255) NOT NULL,
    Author VARCHAR(255),
    ISBN VARCHAR(13) UNIQUE,
    PublishedYear INT,
    Genre VARCHAR(100),
    Quantity INT CHECK (Quantity >= 0)
);

select * from books

-- Table for storing member details
CREATE TABLE Members (
    MemberID INT PRIMARY KEY IDENTITY(1,1),
    Name VARCHAR(255) NOT NULL,
    Email VARCHAR(255) UNIQUE NOT NULL,
    Phone VARCHAR(15),
    Address VARCHAR(255),
    JoinDate DATE DEFAULT GETDATE()
);

select * from Members

-- Table for storing book transactions (borrow and return)
CREATE TABLE Transactions (
    TransactionID INT PRIMARY KEY IDENTITY(1,1),
    MemberID INT FOREIGN KEY REFERENCES Members(MemberID),
    BookID INT FOREIGN KEY REFERENCES Books(BookID),
    BorrowDate DATE DEFAULT GETDATE(),
    ReturnDate DATE NULL,
    Status VARCHAR(20) CHECK (Status IN ('Borrowed', 'Returned'))
);

select * from Transactions
SELECT @@SERVERNAME;

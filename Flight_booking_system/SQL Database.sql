-- STEP 1: Create Database
CREATE DATABASE IF NOT EXISTS flight_booking;

-- STEP 2: Use Database
USE flight_booking;

-- STEP 3: Create Tables

CREATE TABLE IF NOT EXISTS Airlines (
    airline_id INT PRIMARY KEY,
    name VARCHAR(100),
    country VARCHAR(50)
);

CREATE TABLE IF NOT EXISTS Flights (
    flight_id INT PRIMARY KEY,
    airline_id INT,
    departure VARCHAR(50),
    arrival VARCHAR(50),
    departure_time DATETIME,
    arrival_time DATETIME,
    status VARCHAR(20),
    FOREIGN KEY (airline_id) REFERENCES Airlines(airline_id)
);

CREATE TABLE IF NOT EXISTS Customers (
    customer_id INT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(15)
);

CREATE TABLE IF NOT EXISTS Bookings (
    booking_id INT PRIMARY KEY,
    customer_id INT,
    flight_id INT,
    booking_date DATE,
    seat_number VARCHAR(10),
    status VARCHAR(20),
    FOREIGN KEY (customer_id) REFERENCES Customers(customer_id),
    FOREIGN KEY (flight_id) REFERENCES Flights(flight_id)
);

-- STEP 4: Insert Data

INSERT INTO Airlines VALUES
(1, 'Air India', 'India'),
(2, 'Delta Air', 'USA');

INSERT INTO Flights VALUES
(1, 1, 'Delhi', 'Mumbai', '2025-05-10 08:00:00', '2025-05-10 10:00:00', 'On-time'),
(2, 2, 'New York', 'Chicago', '2025-05-11 09:30:00', '2025-05-11 11:15:00', 'Delayed');

INSERT INTO Customers VALUES
(1, 'Ravi', 'ravi@gmail.com', '9999988888'),
(2, 'Sneha', 'sneha@yahoo.com', '8888877777');

INSERT INTO Bookings VALUES
(1, 1, 1, '2025-05-01', 'A12', 'Confirmed'),
(2, 2, 2, '2025-05-02', 'B5', 'Cancelled');

-- STEP 5: View Data (check output)

SELECT * FROM Airlines;
SELECT * FROM Flights;
SELECT * FROM Customers;
SELECT * FROM Bookings;
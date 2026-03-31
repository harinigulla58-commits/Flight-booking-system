import json

# -----------------------------
# FILE NAMES
# -----------------------------
AIRLINE_FILE = "airlines.json"
FLIGHT_FILE = "flights.json"
BOOKING_FILE = "bookings.json"


# -----------------------------
# LOAD DATA
# -----------------------------
def load_data(file_name):
    try:
        with open(file_name, "r") as f:
            return json.load(f)
    except:
        return []


# -----------------------------
# SAVE DATA
# -----------------------------
def save_data(file_name, data):
    with open(file_name, "w") as f:
        json.dump(data, f, indent=4)


# -----------------------------
# ADD AIRLINE
# -----------------------------
def add_airline():
    airlines = load_data(AIRLINE_FILE)

    airline_id = input("Enter Airline ID: ")
    name = input("Enter Airline Name: ")
    country = input("Enter Country: ")

    airlines.append({
        "airline_id": airline_id,
        "name": name,
        "country": country
    })

    save_data(AIRLINE_FILE, airlines)
    print("Airline added successfully!")


# -----------------------------
# ADD FLIGHT
# -----------------------------
def add_flight():
    flights = load_data(FLIGHT_FILE)

    flight_id = input("Enter Flight ID: ")
    airline_id = input("Enter Airline ID: ")
    source = input("Enter Source: ")
    destination = input("Enter Destination: ")
    date = input("Enter Date (YYYY-MM-DD): ")

    flights.append({
        "flight_id": flight_id,
        "airline_id": airline_id,
        "source": source,
        "destination": destination,
        "date": date
    })

    save_data(FLIGHT_FILE, flights)
    print("Flight added successfully!")


# -----------------------------
# BOOK TICKET
# -----------------------------
def book_ticket():
    bookings = load_data(BOOKING_FILE)

    booking_id = input("Enter Booking ID: ")
    passenger_name = input("Enter Passenger Name: ")
    flight_id = input("Enter Flight ID: ")

    bookings.append({
        "booking_id": booking_id,
        "passenger_name": passenger_name,
        "flight_id": flight_id
    })

    save_data(BOOKING_FILE, bookings)
    print("Ticket booked successfully!")


# -----------------------------
# VIEW BOOKINGS
# -----------------------------
def view_bookings():
    bookings = load_data(BOOKING_FILE)

    print("\n---- BOOKINGS ----")
    for b in bookings:
        print("Booking ID:", b["booking_id"])
        print("Passenger:", b["passenger_name"])
        print("Flight ID:", b["flight_id"])
        print("------------------")


# -----------------------------
# MAIN MENU
# -----------------------------
while True:
    print("\nFLIGHT BOOKING SYSTEM")
    print("1. Add Airline")
    print("2. Add Flight")
    print("3. Book Ticket")
    print("4. View Bookings")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_airline()

    elif choice == "2":
        add_flight()

    elif choice == "3":
        book_ticket()

    elif choice == "4":
        view_bookings()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
# Day 55: **kwargs and Keyword-Only Arguments
# Aviation Data Science

# Example 1: **kwargs

def flight_details(**flight_info):
    print(flight_info)


flight_details(
    flight_number="QR720",
    destination="Doha",
    aircraft="Boeing 777",
    passengers=250
)

flight_details(
    flight_number="QR600",
    destination="Doha",
    aircraft="Boeing 700",
    passengers=200
)


# Example 2: Keyword-Only Arguments

def book_flight(flight_number, *, destination):
    print("\nFlight Booking Details")
    print("Flight Number:", flight_number)
    print("Destination:", destination)


book_flight("QR500", destination="London")


# Example 3: Accessing Dictionary Values

def passenger_details(**info):
    print("\nPassenger Details")
    print(info["name"])
    print(info["age"])


passenger_details(name="Anu", age=25)

# Output

{'flight_number': 'QR720', 'destination': 'Doha', 'aircraft': 'Boeing 777', 'passengers': 250}
{'flight_number': 'QR600', 'destination': 'Doha', 'aircraft': 'Boeing 700', 'passengers': 200}

Flight Booking Details
Flight Number: QR500
Destination: London

Passenger Details
Anu
25

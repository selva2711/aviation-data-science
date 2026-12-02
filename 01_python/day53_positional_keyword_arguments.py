# Day 53: Positional and Keyword Arguments
# Aviation Data Science - Python Practice

def calculate_revenue(flight_number, ticket_price, passengers):
    revenue = ticket_price * passengers

    print("Flight Number:", flight_number)
    print("Ticket Price:", ticket_price)
    print("Passengers:", passengers)
    print("Total Revenue:", revenue)


# Example 1: Positional Arguments
print("Positional Arguments")

calculate_revenue("QR720", 8000, 150)


# Example 2: Keyword Arguments
print("\nKeyword Arguments")

calculate_revenue(
    passengers=180,
    flight_number="QR500",
    ticket_price=7500
)


# Example 3: Both Positional and Keyword Arguments
print("\nBoth Positional and Keyword Arguments")

calculate_revenue("QR900", passengers=100, ticket_price=9000)

# Output

Positional Arguments
Flight Number: QR720
Ticket Price: 8000
Passengers: 150
Total Revenue: 1200000

Keyword Arguments
Flight Number: QR500
Ticket Price: 7500
Passengers: 180
Total Revenue: 1350000

Both Positional and Keyword Arguments
Flight Number: QR900
Ticket Price: 9000
Passengers: 100
Total Revenue: 900000

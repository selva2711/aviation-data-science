# Day 54: Default Arguments and *args
# Aviation Data Science - Python Practice

# Example 1: Default Arguments

def flight_details(flight_number, destination="Doha"):
    print("Flight Number:", flight_number)
    print("Destination:", destination)


print("Flight Information")

flight_details("QR720")
flight_details("QR500", "London")


# Example 2: *args

def calculate_total_revenue(*ticket_prices):
    total = sum(ticket_prices)
    return total


print("\nTicket Revenue Analysis")

total_revenue = calculate_total_revenue(
    5000, 7000, 8000, 6000
)

print("Total Ticket Revenue:", total_revenue)

# Output

Flight Information
Flight Number: QR720
Destination: Doha
Flight Number: QR500
Destination: London

Ticket Revenue Analysis
Total Ticket Revenue: 26000

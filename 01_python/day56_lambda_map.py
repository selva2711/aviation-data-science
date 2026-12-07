
# Day 56: Lambda Functions and map()
# Aviation Data Science

# Example 1: Lambda Function

ticket_tax = lambda price: price * 1.10

print("Single Ticket Price Analysis")
print("Original Price:", 5000)
print("Price With Tax:", ticket_tax(5000))


# Example 2: map() Function

ticket_prices = [5000, 7000, 8000, 10000]

updated_prices = list(
    map(ticket_tax, ticket_prices)
)

print("\nMultiple Ticket Price Analysis")
print("Original Prices:", ticket_prices)
print("Prices With Tax:", updated_prices)


# Example 3: Ticket Discount Calculation

discount = lambda price: price * 0.90

discounted_prices = list(
    map(discount, [4000, 6000, 8000])
)

print("\nTicket Discount Analysis")
print("Discounted Prices:", discounted_prices)

# Output

Single Ticket Price Analysis
Original Price: 5000
Price With Tax: 5500.0

Multiple Ticket Price Analysis
Original Prices: [5000, 7000, 8000, 10000]
Prices With Tax: [5500.0, 7700.000000000001, 8800.0, 11000.0]

Ticket Discount Analysis
Discounted Prices: [3600.0, 5400.0, 7200.0]

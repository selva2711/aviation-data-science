
# Day 53: Positional and Keyword Arguments

## Overview

Today, I learned about positional arguments and keyword arguments in Python.

I practiced passing values to functions using different methods with aviation-related examples such as flight revenue calculations.

## 🧠 Topics Covered
- Understanding positional arguments
- Understanding keyword arguments
- Passing values to function parameters
- Understanding argument order
- Using parameter names while calling functions
- Combining positional and keyword arguments

## ✈️ Aviation Examples
- Calculating QR720 flight revenue using positional arguments
- Calculating QR500 flight revenue using keyword arguments
- Calculating QR900 flight revenue using both argument types
- Reusing one function for multiple flight calculations

## 📖 Example

```python
def calculate_revenue(flight_number, ticket_price, passengers):
    revenue = ticket_price * passengers
    return revenue


# Positional Arguments
revenue1 = calculate_revenue("QR720", 8000, 150)

# Keyword Arguments
revenue2 = calculate_revenue(
    flight_number="QR500",
    ticket_price=7500,
    passengers=180
)

print("QR720 Revenue:", revenue1)
print("QR500 Revenue:", revenue2)
```

## Output

```text
QR720 Revenue: 1200000
QR500 Revenue: 1350000
```

## 🔑 Key Learning
- Positional arguments are assigned according to their order.
- Keyword arguments are assigned using parameter names.
- Keyword arguments allow values to be passed in a different order.
- Positional and keyword arguments can be combined.
- Positional arguments must come before keyword arguments when used together.

## 🚀 Progress
- Learned positional arguments.
- Learned keyword arguments.
- Practiced combining both argument types.
- Completed aviation-related Python exercises.
- Successfully executed Python IDLE practice code.

## Conclusion

Today, I learned how to pass arguments to Python functions using positional and keyword arguments.

These concepts are useful for creating flexible and reusable programs for aviation data analysis and airline operations.

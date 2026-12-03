
# Day 54: Default Arguments and *args

## Overview

Today, I learned about default arguments and the *args feature in Python.

I practiced these concepts with aviation-related examples, including flight information and airline ticket revenue calculations.

## 🧠 Topics Covered
- Understanding default arguments
- Assigning default values to function parameters
- Overriding default values
- Understanding *args
- Passing multiple arguments to a function
- Using sum() with *args
- Returning calculated results from functions

## ✈️ Aviation Examples
- Using Doha as the default flight destination
- Changing the destination to London
- Collecting multiple airline ticket prices
- Calculating total ticket revenue using *args

## 📖 Example

```python
def flight_details(flight_number, destination="Doha"):
    print("Flight Number:", flight_number)
    print("Destination:", destination)


flight_details("QR720")
flight_details("QR500", "London")


def calculate_total_revenue(*ticket_prices):
    total = sum(ticket_prices)
    return total


total_revenue = calculate_total_revenue(
    5000, 7000, 8000, 6000
)

print("Total Ticket Revenue:", total_revenue)
```

## Output

```text
Flight Number: QR720
Destination: Doha
Flight Number: QR500
Destination: London
Total Ticket Revenue: 26000
```

## 🔑 Key Learning
- Default arguments provide predefined values to function parameters.
- A default value is used when no other value is provided.
- *args allows a function to accept multiple positional arguments.
- The sum() function calculates the total of numeric values.
- Functions can handle flexible inputs using *args.

## 🚀 Progress
- Learned default arguments.
- Practiced changing default values.
- Learned *args.
- Practiced multiple ticket price calculations.
- Used sum() with *args.
- Completed Day 54 Python practice exercises.

## Conclusion

Today, I learned how to use default arguments and *args in Python functions.

These concepts are useful for handling flexible flight information and analyzing multiple ticket prices in aviation data science.


# Day 55: **kwargs and Keyword-Only Arguments

## Overview

Today, I learned about **kwargs and keyword-only arguments in Python.

I practiced these concepts using aviation-related examples, including flight information and passenger details.

## 🧠 Topics Covered
- Understanding **kwargs
- Passing multiple keyword arguments
- Storing keyword arguments as a dictionary
- Accessing dictionary values
- Understanding keyword-only arguments
- Using the * symbol in function parameters

## ✈️ Aviation Examples
- Storing flight information using **kwargs
- Handling multiple flight details
- Booking flights with keyword-only arguments
- Accessing passenger information

## 📖 Example

```python
def flight_details(**flight_info):
    print(flight_info)


flight_details(
    flight_number="QR720",
    destination="Doha",
    aircraft="Boeing 777",
    passengers=250
)


def book_flight(flight_number, *, destination):
    print("Flight Number:", flight_number)
    print("Destination:", destination)


book_flight("QR500", destination="London")
```

## Output

```text
{'flight_number': 'QR720', 'destination': 'Doha', 'aircraft': 'Boeing 777', 'passengers': 250}

Flight Number: QR500
Destination: London
```

## 🔑 Key Learning
- **kwargs allows a function to accept multiple keyword arguments.
- Keyword arguments are stored as a dictionary.
- Dictionary values can be accessed using their keys.
- Keyword-only arguments must be passed using parameter names.
- The * symbol separates positional parameters from keyword-only parameters.

## 🚀 Progress
- Learned **kwargs.
- Practiced passing multiple keyword arguments.
- Learned keyword-only arguments.
- Practiced accessing dictionary values.
- Completed aviation-related Python exercises.

## Conclusion

Today, I learned how to use **kwargs and keyword-only arguments in Python functions.

These concepts are useful for handling flexible flight and passenger information in aviation data science.

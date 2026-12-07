
# Day 56: Lambda Functions and map()

## Overview

Today, I learned about lambda functions and the map() function in Python.

I practiced these concepts using aviation-related examples, including ticket tax and discount calculations.

## 🧠 Topics Covered
- Understanding lambda functions
- Creating anonymous functions
- Using lambda with parameters
- Understanding the map() function
- Applying a function to multiple list values
- Converting map objects into lists
- Calculating ticket taxes and discounts

## ✈️ Aviation Examples
- Calculating tax on a single flight ticket
- Adding tax to multiple ticket prices
- Calculating discounted ticket prices
- Processing airline ticket prices using map()

## 📖 Example

```python
ticket_tax = lambda price: price * 1.10

ticket_prices = [5000, 7000, 8000, 10000]

updated_prices = list(map(ticket_tax, ticket_prices))

print(updated_prices)
```

## Output

```text
[5500.0, 7700.000000000001, 8800.0, 11000.0]
```

## 🔑 Key Learning
- Lambda functions create small anonymous functions.
- Lambda functions can accept arguments and return expressions.
- map() applies a function to every item in an iterable.
- list() converts the map object into a list.
- Lambda and map() are useful for processing multiple values.

## 🚀 Progress
- Learned lambda functions.
- Practiced anonymous functions.
- Learned the map() function.
- Calculated ticket prices with tax.
- Calculated multiple ticket discounts.
- Completed Day 56 Python practice.

## Conclusion

Today, I learned how to use lambda functions and map() in Python.

These concepts are useful for processing airline ticket prices and performing aviation data calculations.

---

இரண்டு files-யும் GitHub-ல் upload செய்துவிட்டு `Day 56 uploaded` என்று சொல்லுங்கள். அடுத்து handwritten revision notes உருவாக்கலாம். 😊

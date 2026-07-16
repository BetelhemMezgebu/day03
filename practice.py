#1. Unique cities. Given a list with repeated city names, use a set to print the distinct cities, then
#the count.
# List with repeated city names
cities = ["Addis Ababa", "Adama", "Bahir Dar", "Addis Ababa", "Hawassa", "Adama"]

# Convert list to a set
unique_cities = set(cities)

# Print distinct cities
print("Distinct cities:", unique_cities)

# Print the count
print("Number of distinct cities:", len(unique_cities))
# Price report. Make a dictionary of five grocery items and prices in ETB. Loop with .items() to print each on its own line.
# Dictionary of grocery items and prices (ETB)
grocery_prices = {
    "beer": 120,
    "soft-drink": 95,
    "Milk": 80,
    
}

# Print each item and its price
for item, price in grocery_prices.items():
    print(f"{item}: {price} ETB")
    # 3. Tax comprehension. Given prices = [100, 250, 400, 80], use one comprehension to build a list with 15% tax added.
    # Original prices
prices = [100, 250, 400, 80]

# Add 15% tax
prices_with_tax = [price * 1.15 for price in prices]

# Print the new list
print(prices_with_tax)
# Cheap items. From the same list, use a comprehension with a condition to keep only prices
# under 200.
# Original prices
prices = [100, 250, 400, 80]

# Keep only prices under 200
cheap_items = [price for price in prices if price < 200]

# Print the result
print(cheap_items)
# 5. Write & read. Write three customer names to names.txt, then open it and print each name
# back, one per line.
# Write three customer names to names.txt
with open("names.txt", "w") as file:
    file.write("Abel\n")
    file.write("Betelhem\n")
    file.write("Sara\n")

# Read the file and print each name
with open("names.txt", "r") as file:
    for name in file:
        print(name.strip())
#         Safe division. Ask the user for a number and divide 1000 by it, catching both ValueError and
# ZeroDivisionError.
try:
    number = float(input("Enter a number: "))
    result = 1000 / number
    print("Result:", result)

except ValueError:
    print("Invalid input! Please enter a valid number.")

except ZeroDivisionError:
    print("Error! You cannot divide by zero.")
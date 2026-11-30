# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = {}
total_investment = 0

print("===================================")
print("      STOCK PORTFOLIO TRACKER")
print("===================================")

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

while True:

    stock_name = input("\nEnter stock name (or DONE to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not available! Please try again.")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero!")
            continue

    except ValueError:
        print("Please enter a valid number!")
        continue

    price = stock_prices[stock_name]

    investment = price * quantity

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    total_investment += investment

    print(f"{stock_name} added successfully!")
    print(f"Investment: ${investment}")

# Display portfolio
print("\n===================================")
print("         YOUR PORTFOLIO")
print("===================================")

for stock, quantity in portfolio.items():

    price = stock_prices[stock]
    investment = price * quantity

    print(f"{stock} | Quantity: {quantity} | Price: ${price} | Total: ${investment}")

print("-----------------------------------")
print(f"Total Investment: ${total_investment}")
print("===================================")

# Save result in text file
with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("=======================\n\n")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        investment = price * quantity

        file.write(
            f"{stock} | Quantity: {quantity} | "
            f"Price: ${price} | Total: ${investment}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")

# Stock Portfolio Tracker

# Predefined stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 190
}

total_investment = 0
portfolio = []

print("===== STOCK PORTFOLIO TRACKER =====")

while True:
    stock_name = input("\nEnter stock name (or 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found! Please try again.")
        continue

    quantity = int(input("Enter quantity: "))

    if quantity <= 0:
        print("Please enter a positive quantity.")
        continue

    price = stock_prices[stock_name]
    investment = price * quantity

    total_investment += investment

    portfolio.append((stock_name, quantity, price, investment))

    print("Stock added successfully!")

print("\n===== YOUR STOCK PORTFOLIO =====")

for stock, qty, price, value in portfolio:
    print(f"{stock} | Quantity: {qty} | Price: ${price} | Value: ${value}")

print("\nTotal Investment: $", total_investment)

# Save results to a text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO REPORT\n")
    for stock, qty, price, value in portfolio:
        file.write(f"{stock} - Quantity: {qty}, Price: ${price}, Value: ${value}\n")

    file.write(f"\nTotal Investment: ${total_investment}")

print("\nPortfolio saved successfully!")

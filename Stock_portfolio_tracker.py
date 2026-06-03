import csv

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

total_investment = 0
portfolio = []

print("=== Stock Portfolio Tracker ===")

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    quantity = int(input("Enter quantity: "))

    investment = stock_prices[stock] * quantity
    total_investment += investment

    portfolio.append([stock, quantity, stock_prices[stock], investment])

print("\nPortfolio Summary")
print("-" * 30)

for item in portfolio:
    print(
        f"Stock: {item[0]}, Qty: {item[1]}, "
        f"Price: ${item[2]}, Value: ${item[3]}"
    )

print(f"\nTotal Investment Value: ${total_investment}")

# Save to CSV
with open("portfolio.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Stock", "Quantity", "Price", "Investment"])

    for row in portfolio:
        writer.writerow(row)

    writer.writerow([])
    writer.writerow(["Total Investment", total_investment])

print("\nPortfolio saved to portfolio.csv")
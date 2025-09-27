# Task 2: Stock Portfolio Tracker

# Hardcoded dictionary with stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 135,
    "AMZN": 140,
    "MSFT": 330
}

portfolio = {}

print("📊 Welcome to Stock Portfolio Tracker 📊")
print("Available stocks and their prices (USD):")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

while True:
    stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").upper()
    if stock_name == "DONE":
        break
    if stock_name not in stock_prices:
        print("❌ Stock not found. Please choose from available stocks.")
        continue
    try:
        quantity = int(input(f"Enter quantity of {stock_name}: "))
        if stock_name in portfolio:
            portfolio[stock_name] += quantity
        else:
            portfolio[stock_name] = quantity
    except ValueError:
        print("⚠️ Please enter a valid number.")

# Calculate total investment
total_value = 0
print("\n📌 Your Portfolio Summary:")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}")
    total_value += value

print(f"\n💰 Total Investment Value: ${total_value}")

# Save results to a text file
save = input("\nDo you want to save the result to a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio_summary.txt", "w") as f:
        f.write("📌 Portfolio Summary:\n")
        for stock, qty in portfolio.items():
            value = stock_prices[stock] * qty
            f.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}\n")
        f.write(f"\n💰 Total Investment Value: ${total_value}\n")
    print("✅ Portfolio saved to 'portfolio_summary.txt'")

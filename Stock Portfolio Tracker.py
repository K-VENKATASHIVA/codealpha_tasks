# Stock Portfolio Tracker (Multi-Stock Input Version)

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 135,
    "MSFT": 320
}

portfolio = {}
total_value = 0

print("📈 Welcome to Stock Portfolio Tracker 📊")
print("Available stocks and their prices (per share):")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\n💡 Tip: You can enter multiple stocks in one line like: AAPL 10, MSFT 5, TSLA 3")
print("Type 'done' to finish.\n")

while True:
    entry = input("Enter stocks and quantities: ").strip()
    
    if entry.lower() == "done":
        break

    try:
        # Split by comma to get each "symbol quantity" pair
        items = entry.split(",")
        for item in items:
            parts = item.strip().split()
            if len(parts) != 2:
                print(f"⚠️ Invalid format: {item.strip()} (use SYMBOL QUANTITY)")
                continue
            
            stock_name = parts[0].upper()
            if stock_name not in stock_prices:
                print(f"❌ Stock '{stock_name}' not found! Available: {', '.join(stock_prices.keys())}")
                continue

            try:
                quantity = int(parts[1])
            except ValueError:
                print(f"⚠️ Invalid quantity for {stock_name}. Skipped.")
                continue

            # Add to portfolio
            portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    except Exception as e:
        print("⚠️ Error processing input:", e)

# Calculate total investment value
print("\n📊 Portfolio Summary:")
for stock, qty in portfolio.items():
    value = qty * stock_prices[stock]
    total_value += value
    print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${value}")

print(f"\n💰 Total Investment Value: ${total_value}")

# Optional: Save to a file
save_option = input("\nDo you want to save this to 'portfolio.txt'? (yes/no): ").strip().lower()
if save_option == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${qty * stock_prices[stock]}\n")
        file.write(f"\nTotal Investment Value: ${total_value}")
    print("✅ Portfolio saved to 'portfolio.txt'")

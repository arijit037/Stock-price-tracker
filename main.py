import yfinance as yf
import matplotlib.pyplot as plt
from plyer import notification
from config import PRICE_ALERT

# -----------------------------------------
# User Input
# -----------------------------------------

stock_name = input("Enter Stock Symbol (Example: AAPL, TSLA, MSFT): ")

# -----------------------------------------
# Fetch Stock Data
# -----------------------------------------

stock = yf.Ticker(stock_name)

history = stock.history(period="7d")

# -----------------------------------------
# Error Handling
# -----------------------------------------

if history.empty:

    print("Invalid Stock Symbol")

    exit()

# -----------------------------------------
# Get Current Price
# -----------------------------------------

current_price = history["Close"].iloc[-1]

print("\n========== STOCK DETAILS ==========\n")

print(f"Stock: {stock_name}")

print(f"Current Price: ${round(current_price, 2)}")

# -----------------------------------------
# Notification Alert
# -----------------------------------------

if current_price > PRICE_ALERT:

    notification.notify(
        title="Stock Price Alert",
        message=f"{stock_name} crossed ${PRICE_ALERT}",
        timeout=5
    )

# -----------------------------------------
# Plot Graph
# -----------------------------------------

plt.figure(figsize=(10, 5))

plt.plot(history.index, history["Close"], marker='o')

plt.title(f"{stock_name} Stock Price (7 Days)")

plt.xlabel("Date")

plt.ylabel("Closing Price")

plt.grid(True)

# Save graph
plt.savefig("stock_chart.png")

# Show graph
plt.show()

print("\nStock chart saved successfully!")
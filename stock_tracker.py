
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 300,
    "AMZN": 150,
    "MSFT": 220
}

print(" Stock Portfolio Tracker")


stock_name = input("Enter stock name: ").upper()


if stock_name in stock_prices:

    quantity = int(input("Enter quantity: "))

    price = stock_prices[stock_name]

    total = price * quantity

    
    print("\n Investment Summary")
    print("Stock:", stock_name)
    print("Price:", price)
    print("Quantity:", quantity)
    print("Total Investment:", total)

    
    file = open("portfolio.txt", "w")

    file.write("Stock Portfolio Tracker\n")
    file.write(f"Stock: {stock_name}\n")
    file.write(f"Price: {price}\n")
    file.write(f"Quantity: {quantity}\n")
    file.write(f"Total Investment: {total}\n")

    file.close()

    print("\n Portfolio saved to portfolio.txt")

else:
    print(" Stock not found!")
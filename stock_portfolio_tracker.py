stocks={
     "AAPL": 180,
      "TSLA": 250,
      "GOOGL": 140,
      "AMZN": 190,
      "META": 600,
      "NFLX": 700,
      "TCS": 40
}
total_investment=0
print("------Welcome to Stock Portfolio Tracker------")
print("Available Stock: \n",stocks)

while True:
    stock_name=input("Enter the Stock Name (or type finish): ").upper()

    if stock_name=="FINISH":
        break

    if stock_name in stocks:
        quantity=int(input("Enter the Quantity: "))
        investment = stocks.get(stock_name) * quantity

        print("Stock Value:", stocks.get(stock_name))
        print("Total Value:", investment)

        total_investment = total_investment + investment

    else:
        print("Stock not available!")

print("----- Portfolio Summary -----")
print("Total Investment Value:", total_investment)
print("Thank you for using Stock Portfolio Tracker!")



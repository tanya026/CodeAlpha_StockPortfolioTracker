b # ================================================
# CodeAlpha Internship - Task 2: Stock Portfolio Tracker
# ================================================

import csv
import datetime

# ── Hardcoded Stock Prices (Dictionary) ──────────
STOCK_PRICES = {
    "AAPL":     180,   # Apple
    "TSLA":     250,   # Tesla
    "GOOGL":    140,   # Google
    "AMZN":     175,   # Amazon
    "MSFT":     380,   # Microsoft
    "META":     500,   # Meta
    "NFLX":     600,   # Netflix
    "RELIANCE": 2900,  # Reliance Industries
    "TCS":      3800,  # Tata Consultancy Services
    "INFY":     1500,  # Infosys
}

COMPANIES = {
    "AAPL":     "Apple",
    "TSLA":     "Tesla",
    "GOOGL":    "Google",
    "AMZN":     "Amazon",
    "MSFT":     "Microsoft",
    "META":     "Meta",
    "NFLX":     "Netflix",
    "RELIANCE": "Reliance Industries",
    "TCS":      "Tata Consultancy",
    "INFY":     "Infosys",
}

# ── Display Available Stocks ─────────────────────
def show_available_stocks():
    print("\n" + "=" * 45)
    print("        AVAILABLE STOCKS & PRICES")
    print("=" * 45)
    print(f"  {'Symbol':<12} {'Company':<20} {'Price':>8}")
    print("-" * 45)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<12} {COMPANIES[symbol]:<20} ${price:>6}")
    print("=" * 45)

# ── Add Stocks to Portfolio ──────────────────────
def add_stocks():
    portfolio = {}
    show_available_stocks()

    print("\nEnter stock details (type 'done' when finished):")
    print("-" * 45)

    while True:
        stock = input("\nEnter Stock Symbol (e.g. AAPL): ").upper().strip()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print(f"  X '{stock}' not found! Please choose from the list above.")
            continue

        try:
            qty = int(input(f"Enter quantity for {stock}: "))
            if qty <= 0:
                print("  X Quantity must be greater than 0!")
                continue
        except ValueError:
            print("  X Please enter a valid number!")
            continue

        if stock in portfolio:
            portfolio[stock] += qty
            print(f"  OK Updated {stock} — Total quantity: {portfolio[stock]}")
        else:
            portfolio[stock] = qty
            print(f"  OK {stock} added successfully!")

    return portfolio

# ── Display Portfolio Summary ────────────────────
def display_portfolio(portfolio):
    if not portfolio:
        print("\n  Portfolio is empty!")
        return 0

    total_investment = 0

    print("\n" + "=" * 55)
    print("              YOUR PORTFOLIO SUMMARY")
    print("=" * 55)
    print(f"  {'Stock':<10} {'Qty':>5} {'Price':>10} {'Total Value':>12}")
    print("-" * 55)

    for stock, qty in portfolio.items():
        price = STOCK_PRICES[stock]
        value = price * qty
        total_investment += value
        print(f"  {stock:<10} {qty:>5} ${price:>9} ${value:>11,}")

    print("-" * 55)
    print(f"  {'TOTAL INVESTMENT':>30}  ${total_investment:>11,}")
    print("=" * 55)

    return total_investment

# ── Save to TXT File ─────────────────────────────
def save_to_txt(portfolio, total):
    filename = "portfolio_report.txt"
    now = datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p")

    with open(filename, "w") as f:
        f.write("=" * 50 + "\n")
        f.write("       STOCK PORTFOLIO REPORT\n")
        f.write(f"       Date: {now}\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"  {'Stock':<10} {'Qty':>5} {'Price':>10} {'Total':>12}\n")
        f.write("-" * 50 + "\n")

        for stock, qty in portfolio.items():
            price = STOCK_PRICES[stock]
            value = price * qty
            f.write(f"  {stock:<10} {qty:>5} ${price:>9} ${value:>11,}\n")

        f.write("-" * 50 + "\n")
        f.write(f"  {'TOTAL INVESTMENT':>30}  ${total:>11,}\n")
        f.write("=" * 50 + "\n")

    print(f"\n  Report saved as '{filename}'")

# ── Save to CSV File ─────────────────────────────
def save_to_csv(portfolio, total):
    filename = "portfolio_report.csv"
    now = datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p")

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock Symbol", "Quantity", "Price per Share", "Total Value"])

        for stock, qty in portfolio.items():
            price = STOCK_PRICES[stock]
            value = price * qty
            writer.writerow([stock, qty, f"${price}", f"${value:,}"])

        writer.writerow([])
        writer.writerow(["", "", "TOTAL INVESTMENT", f"${total:,}"])
        writer.writerow(["Report generated on", now])

    print(f"  Report saved as '{filename}'")

# ── Main Function ────────────────────────────────
def main():
    print("=" * 45)
    print("   Welcome to Stock Portfolio Tracker!")
    print("        CodeAlpha Python Internship")
    print("=" * 45)

    while True:
        print("\n MENU:")
        print("  1. Add Stocks to Portfolio")
        print("  2. View Available Stocks")
        print("  3. Exit")

        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice == "1":
            portfolio = add_stocks()

            if portfolio:
                total = display_portfolio(portfolio)

                print("\n Do you want to save the report?")
                print("  1. Save as TXT")
                print("  2. Save as CSV")
                print("  3. Save both")
                print("  4. Don't save")

                save_choice = input("\nEnter choice (1/2/3/4): ").strip()

                if save_choice == "1":
                    save_to_txt(portfolio, total)
                elif save_choice == "2":
                    save_to_csv(portfolio, total)
                elif save_choice == "3":
                    save_to_txt(portfolio, total)
                    save_to_csv(portfolio, total)
                else:
                    print("\n  Report not saved.")

        elif choice == "2":
            show_available_stocks()

        elif choice == "3":
            print("\n  Thank you for using Stock Portfolio Tracker!")
            print("  Goodbye!\n")
            break

        else:
            print("\n  Invalid choice! Please enter 1, 2, or 3.")

# ── Run ──────────────────────────────────────────
if __name__ == "__main__":
    main()# ================================================
# CodeAlpha Internship - Task 2: Stock Portfolio Tracker
# ================================================

import csv
import datetime

# ── Hardcoded Stock Prices (Dictionary) ──────────
STOCK_PRICES = {
    "AAPL":     180,   # Apple
    "TSLA":     250,   # Tesla
    "GOOGL":    140,   # Google
    "AMZN":     175,   # Amazon
    "MSFT":     380,   # Microsoft
    "META":     500,   # Meta
    "NFLX":     600,   # Netflix
    "RELIANCE": 2900,  # Reliance Industries
    "TCS":      3800,  # Tata Consultancy Services
    "INFY":     1500,  # Infosys
}

COMPANIES = {
    "AAPL":     "Apple",
    "TSLA":     "Tesla",
    "GOOGL":    "Google",
    "AMZN":     "Amazon",
    "MSFT":     "Microsoft",
    "META":     "Meta",
    "NFLX":     "Netflix",
    "RELIANCE": "Reliance Industries",
    "TCS":      "Tata Consultancy",
    "INFY":     "Infosys",
}

# ── Display Available Stocks ─────────────────────
def show_available_stocks():
    print("\n" + "=" * 45)
    print("        AVAILABLE STOCKS & PRICES")
    print("=" * 45)
    print(f"  {'Symbol':<12} {'Company':<20} {'Price':>8}")
    print("-" * 45)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<12} {COMPANIES[symbol]:<20} ${price:>6}")
    print("=" * 45)

# ── Add Stocks to Portfolio ──────────────────────
def add_stocks():
    portfolio = {}
    show_available_stocks()

    print("\nEnter stock details (type 'done' when finished):")
    print("-" * 45)

    while True:
        stock = input("\nEnter Stock Symbol (e.g. AAPL): ").upper().strip()

        if stock == "DONE":
            break

        if stock not in STOCK_PRICES:
            print(f"  X '{stock}' not found! Please choose from the list above.")
            continue

        try:
            qty = int(input(f"Enter quantity for {stock}: "))
            if qty <= 0:
                print("  X Quantity must be greater than 0!")
                continue
        except ValueError:
            print("  X Please enter a valid number!")
            continue

        if stock in portfolio:
            portfolio[stock] += qty
            print(f"  OK Updated {stock} — Total quantity: {portfolio[stock]}")
        else:
            portfolio[stock] = qty
            print(f"  OK {stock} added successfully!")

    return portfolio

# ── Display Portfolio Summary ────────────────────
def display_portfolio(portfolio):
    if not portfolio:
        print("\n  Portfolio is empty!")
        return 0

    total_investment = 0

    print("\n" + "=" * 55)
    print("              YOUR PORTFOLIO SUMMARY")
    print("=" * 55)
    print(f"  {'Stock':<10} {'Qty':>5} {'Price':>10} {'Total Value':>12}")
    print("-" * 55)

    for stock, qty in portfolio.items():
        price = STOCK_PRICES[stock]
        value = price * qty
        total_investment += value
        print(f"  {stock:<10} {qty:>5} ${price:>9} ${value:>11,}")

    print("-" * 55)
    print(f"  {'TOTAL INVESTMENT':>30}  ${total_investment:>11,}")
    print("=" * 55)

    return total_investment

# ── Save to TXT File ─────────────────────────────
def save_to_txt(portfolio, total):
    filename = "portfolio_report.txt"
    now = datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p")

    with open(filename, "w") as f:
        f.write("=" * 50 + "\n")
        f.write("       STOCK PORTFOLIO REPORT\n")
        f.write(f"       Date: {now}\n")
        f.write("=" * 50 + "\n\n")
        f.write(f"  {'Stock':<10} {'Qty':>5} {'Price':>10} {'Total':>12}\n")
        f.write("-" * 50 + "\n")

        for stock, qty in portfolio.items():
            price = STOCK_PRICES[stock]
            value = price * qty
            f.write(f"  {stock:<10} {qty:>5} ${price:>9} ${value:>11,}\n")

        f.write("-" * 50 + "\n")
        f.write(f"  {'TOTAL INVESTMENT':>30}  ${total:>11,}\n")
        f.write("=" * 50 + "\n")

    print(f"\n  Report saved as '{filename}'")

# ── Save to CSV File ─────────────────────────────
def save_to_csv(portfolio, total):
    filename = "portfolio_report.csv"
    now = datetime.datetime.now().strftime("%Y-%m-%d %I:%M %p")

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Stock Symbol", "Quantity", "Price per Share", "Total Value"])

        for stock, qty in portfolio.items():
            price = STOCK_PRICES[stock]
            value = price * qty
            writer.writerow([stock, qty, f"${price}", f"${value:,}"])

        writer.writerow([])
        writer.writerow(["", "", "TOTAL INVESTMENT", f"${total:,}"])
        writer.writerow(["Report generated on", now])

    print(f"  Report saved as '{filename}'")

# ── Main Function ────────────────────────────────
def main():
    print("=" * 45)
    print("   Welcome to Stock Portfolio Tracker!")
    print("        CodeAlpha Python Internship")
    print("=" * 45)

    while True:
        print("\n MENU:")
        print("  1. Add Stocks to Portfolio")
        print("  2. View Available Stocks")
        print("  3. Exit")

        choice = input("\nEnter your choice (1/2/3): ").strip()

        if choice == "1":
            portfolio = add_stocks()

            if portfolio:
                total = display_portfolio(portfolio)

                print("\n Do you want to save the report?")
                print("  1. Save as TXT")
                print("  2. Save as CSV")
                print("  3. Save both")
                print("  4. Don't save")

                save_choice = input("\nEnter choice (1/2/3/4): ").strip()

                if save_choice == "1":
                    save_to_txt(portfolio, total)
                elif save_choice == "2":
                    save_to_csv(portfolio, total)
                elif save_choice == "3":
                    save_to_txt(portfolio, total)
                    save_to_csv(portfolio, total)
                else:
                    print("\n  Report not saved.")

        elif choice == "2":
            show_available_stocks()

        elif choice == "3":
            print("\n  Thank you for using Stock Portfolio Tracker!")
            print("  Goodbye!\n")
            break

        else:
            print("\n  Invalid choice! Please enter 1, 2, or 3.")

# ── Run ──────────────────────────────────────────
if __name__ == "__main__":
    main()2
    
# ============================================
# Stock Portfolio Tracker
# Developed in Python
# ============================================

import csv

# Hardcoded stock prices (10 companies only)
stock_prices = {
    'NFLX': 180,       # Netflix
    'META': 320,       # Meta Platforms
    'NVDA': 140,      # NVIDIA
    'WMT': 135,       # Walmart
    'FORD': 250,       # Ford
    'HCLTECH': 3900,   # HCL Technologies
    'WIPRO': 1650,     # Wipro
    'ADANIENT': 2950,  # Adani Enterprises
    'ICICIBANK': 1750, # ICICI Bank
    'SBIN': 470        # State Bank of India
}

portfolio = []
total_investment = 0

print('=' * 50)
print('         STOCK PORTFOLIO TRACKER')
print('=' * 50)

print('\nAvailable Stocks:')
for stock, price in stock_prices.items():
    print(f'{stock} : ₹{price}')

print('\nEnter stock details.')
print("Type 'DONE' when finished.\n")

while True:

    stock_name = input('Enter Stock Symbol: ').upper()

    if stock_name == 'DONE':
        break

    if stock_name not in stock_prices:
        print('Stock not available. Please choose from the list.\n')
        continue

    try:
        quantity = int(input('Enter Quantity: '))

        if quantity <= 0:
            print('Quantity must be greater than zero.\n')
            continue

    except ValueError:
        print('Please enter a valid number.\n')
        continue

    price = stock_prices[stock_name]
    investment = price * quantity
    total_investment += investment

    portfolio.append([stock_name, quantity, price, investment])

    print('Stock added successfully!\n')

# Display Portfolio Summary
print('\n' + '=' * 60)
print('PORTFOLIO SUMMARY')
print('=' * 60)

print('{:<12} {:<10} {:<12} {:<15}'.format(
    'Stock', 'Quantity', 'Price', 'Investment'))

for item in portfolio:
    print('{:<12} {:<10} ₹{:<11} ₹{:<14}'.format(
        item[0], item[1], item[2], item[3]))

print('-' * 60)
print(f'Total Investment Value : ₹{total_investment}')
print('-' * 60)

# Save report in TXT file
with open('portfolio_report.txt', 'w', encoding='utf-8') as file:

    file.write('STOCK PORTFOLIO REPORT\n')
    file.write('=' * 50 + '\n')

    for item in portfolio:
        file.write(
            f'{item[0]} | Quantity: {item[1]} | '
            f'Price: ₹{item[2]} | '
            f'Investment: ₹{item[3]}\n'
        )

    file.write('\n')
    file.write(f'Total Investment: ₹{total_investment}')

# Save report in CSV file
with open('portfolio_report.csv', 'w', newline='') as file:

    writer = csv.writer(file)

    writer.writerow(['Stock', 'Quantity', 'Price', 'Investment'])
    writer.writerows(portfolio)

    writer.writerow([])
    writer.writerow(['', '', 'Total', total_investment])

print('\nPortfolio saved successfully.')
print('Generated files:')
print('1. portfolio_report.txt')
print('2. portfolio_report.csv')
print('\nThank you for using Stock Portfolio Tracker!')
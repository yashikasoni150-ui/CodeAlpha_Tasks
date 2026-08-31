📈 CodeAlpha Stock Portfolio Tracker

📌 Project Overview

CodeAlpha Stock Portfolio Tracker is a simple Python-based application designed to calculate and track the total investment value of selected stocks.

The program provides a predefined list of 10 companies with hardcoded stock prices. The user can select stocks, enter the quantity purchased, and the program calculates the investment value for each stock and the total portfolio investment.

The portfolio details are displayed on the screen and automatically saved into both TXT and CSV files.

---

🎯 Objective

The main objectives of this project are:

- To build a simple stock portfolio tracking application using Python.
- To practice working with dictionaries and lists.
- To perform basic financial calculations.
- To implement user input and validation.
- To understand file handling in Python.
- To generate TXT and CSV reports.
- To create a practical Python project suitable for an internship.

---

🛠️ Technologies Used

- Programming Language: Python 3
- Modules: "csv"
- Interface: Command Line / Terminal
- File Formats: TXT and CSV

No external libraries are required.

---

📚 Python Concepts Used

This project demonstrates:

- Variables
- Dictionaries
- Lists
- "for" loops
- "while" loops
- "if-else" conditions
- "try-except"
- User input
- String methods
- Arithmetic operations
- Functions of built-in modules
- File handling
- CSV file handling
- Formatted strings

---

✨ Features

1. Predefined Stock Prices

The application contains 10 predefined stocks:

Symbol| Company
NFLX| Netflix
META| Meta Platforms
NVDA| NVIDIA
WMT| Walmart
FORD| Ford
HCLTECH| HCL Technologies
WIPRO| Wipro
ADANIENT| Adani Enterprises
ICICIBANK| ICICI Bank
SBIN| State Bank of India

«Note: The prices in this project are hardcoded sample values for educational purposes. They are not live market prices.»

---

2. Stock Selection

The user enters a stock symbol from the available list.

For example:

Enter Stock Symbol: NVDA

The program checks whether the entered stock is available.

---

3. Quantity Input

The user enters the number of shares they want to track.

Example:

Enter Quantity: 5

The program validates that the quantity is greater than zero.

---

4. Investment Calculation

The investment value is calculated using:

Investment = Stock Price × Quantity

For example:

Stock Price = ₹140
Quantity = 5

Investment = ₹140 × 5
Investment = ₹700

---

5. Portfolio Summary

After entering all stocks, the program displays:

- Stock symbol
- Quantity
- Stock price
- Investment value
- Total investment value

---

6. TXT Report

The portfolio is saved in:

portfolio_report.txt

The file contains the selected stocks and total investment.

---

7. CSV Report

The program also creates:

portfolio_report.csv

The CSV file contains structured portfolio information that can be opened using spreadsheet applications such as Microsoft Excel.

---

📂 Project Structure

CodeAlpha-Stock-Portfolio-Tracker/
│
├── CodeAlpha_Stock Portfolio Tracker.py
├── portfolio_report.txt
├── portfolio_report.csv
└── README.md

The two report files are generated automatically after the program is completed.

---

▶️ How to Run the Project

Step 1: Install Python

Make sure Python 3 is installed.

Check the installation using:

python --version

---

Step 2: Open the Project Folder

Open the folder containing:

CodeAlpha_Stock Portfolio Tracker.py

---

Step 3: Run the Program

Because the filename contains spaces, use quotation marks:

python "CodeAlpha_Stock Portfolio Tracker.py"

---

💻 Sample Output

==================================================
         STOCK PORTFOLIO TRACKER
==================================================

Available Stocks:
NFLX : ₹180
META : ₹320
NVDA : ₹140
WMT : ₹135
FORD : ₹250
HCLTECH : ₹3900
WIPRO : ₹1650
ADANIENT : ₹2950
ICICIBANK : ₹1750
SBIN : ₹470

Enter stock details.
Type 'DONE' when finished.

Enter Stock Symbol: NVDA
Enter Quantity: 5
Stock added successfully!

Enter Stock Symbol: WIPRO
Enter Quantity: 2
Stock added successfully!

Enter Stock Symbol: DONE

============================================================
PORTFOLIO SUMMARY
============================================================
Stock        Quantity   Price        Investment
NVDA         5          ₹140          ₹700
WIPRO        2          ₹1650         ₹3300
------------------------------------------------------------
Total Investment Value : ₹4000
------------------------------------------------------------

Portfolio saved successfully.
Generated files:
1. portfolio_report.txt
2. portfolio_report.csv

Thank you for using Stock Portfolio Tracker!

---

🔍 How the Program Works

Step 1: Import CSV

The program starts with:

import csv

The "csv" module is used to create and write the portfolio report in CSV format.

---

Step 2: Store Stock Prices

A Python dictionary is used:

stock_prices = {
    'NFLX': 180,
    'META': 320,
    ...
}

The stock symbol is the key, while the stock price is the value.

---

Step 3: Create Portfolio

An empty list stores the stocks selected by the user:

portfolio = []

Each selected stock is stored with:

Stock Symbol
Quantity
Price
Investment

---

Step 4: Calculate Investment

The program gets the stock price:

price = stock_prices[stock_name]

Then calculates:

investment = price * quantity

The value is added to the total investment:

total_investment += investment

---

Step 5: Validate User Input

The program uses "try-except" to handle invalid quantity input.

try:
    quantity = int(input('Enter Quantity: '))

If the user enters something that cannot be converted into an integer, the program displays an error message instead of crashing.

---

Step 6: Generate TXT Report

The program uses:

with open('portfolio_report.txt', 'w', encoding='utf-8') as file:

This creates a TXT file and writes the portfolio information into it.

---

Step 7: Generate CSV Report

The "csv.writer()" function is used to create the CSV report:

writer = csv.writer(file)

The program then writes the headings and portfolio information into the CSV file.

---

⚠️ Limitations

- Stock prices are hardcoded.
- Prices are not updated automatically.
- The application does not connect to a real stock market API.
- It does not track profit or loss.
- It does not store historical portfolio values.
- It does not provide live market data.
- It is a command-line application.

---

🚀 Future Enhancements

The project can be improved by adding:

- Live stock prices using a stock market API.
- Profit and loss calculation.
- Portfolio history.
- Buy and sell transactions.
- Multiple user portfolios.
- Graphical User Interface (GUI).
- Database integration.
- Stock price charts.
- Portfolio performance analysis.
- Search functionality for stocks.
- Automatic report generation.
- Real-time market updates.

---

📊 Learning Outcomes

Through this project, I learned how to:

- Use Python dictionaries to store structured data.
- Work with lists to manage portfolio information.
- Perform calculations using user-provided values.
- Validate user input using "try-except".
- Use loops for repeated user interaction.
- Handle files using Python's "open()" function.
- Generate CSV files using the "csv" module.
- Structure a practical command-line application.
- Organize and display calculated data clearly.

---

👨‍💻 Project Information

Project Name: CodeAlpha Stock Portfolio Tracker
File Name: "CodeAlpha_Stock Portfolio Tracker.py"
Language: Python
Project Type: Console-Based Application
Difficulty: Beginner
Purpose: Python Internship Project

---

📄 Conclusion

The CodeAlpha Stock Portfolio Tracker is a beginner-friendly Python project that demonstrates how programming can be applied to a practical financial use case.

The project uses dictionaries, lists, loops, conditional statements, exception handling, calculations, and file handling to create a simple portfolio tracking system.

Although the current version uses hardcoded sample stock prices, it provides a strong foundation for future improvements such as live market data, profit and loss tracking, databases, graphical interfaces, and portfolio analytics.
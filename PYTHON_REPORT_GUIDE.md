# Python Report Guide

This file gives report-ready content for the Python version of Campus Cashbook.

## Project Title

Campus Cashbook: Student Expense Tracker Using Streamlit, Pandas, and Matplotlib

## Abstract

Campus Cashbook is a student expense tracker designed to record daily expenses and provide monthly spending analytics. The Python version is built using Streamlit for the user interface, Pandas for data handling, and Matplotlib for chart visualization. The system allows students to enter expenses with date, category, amount, payment mode, and notes. It stores the data in a CSV file and generates useful insights such as total monthly spending, remaining budget, average daily spending, top spending category, pie chart analysis, and daily spending trends. The project helps students improve financial awareness and encourages responsible spending habits.

## Introduction

Students often spend money on food, transport, books, rent, entertainment, health, and shopping. These small daily expenses can become difficult to manage if they are not recorded properly. Campus Cashbook solves this problem by providing a simple digital dashboard where students can track expenses and understand their monthly spending pattern.

The Python version of this project uses Streamlit to create an interactive web application. It uses Pandas to read, process, filter, and group expense data. Matplotlib is used to generate charts such as a pie chart for category-wise spending and a line chart for daily spending trends.

## Problem Statement

Many students do not have a proper system to track daily expenses. This can lead to overspending, poor budget planning, and lack of financial awareness. A simple and visual expense tracker can help students understand where their money is going and how they can control unnecessary spending.

## Objectives

- To create a simple expense tracking application for students.
- To record daily expenses with category, amount, date, payment mode, and note.
- To calculate monthly total spending.
- To compare total spending with a monthly budget.
- To show category-wise spending using a pie chart.
- To show daily spending trends using a line chart.
- To store expense records in a CSV file.
- To help students develop better budgeting habits.

## Tools and Technologies

### Python

Python is used as the main programming language because it is simple, readable, and suitable for data analysis applications.

### Streamlit

Streamlit is used to build the web interface. It provides form inputs, buttons, sidebars, metrics, tables, and chart display features with less code.

### Pandas

Pandas is used for data storage and analysis. It helps read CSV data, convert dates, filter expenses by month, group expenses by category, and calculate totals.

### Matplotlib

Matplotlib is used to generate visual charts. The project uses it for pie charts and daily trend line charts.

### CSV File

The project stores expenses in `student_expenses.csv`. CSV storage is simple and suitable for a student-level project.

## System Modules

### 1. Expense Entry Module

This module allows the user to enter:

- Date
- Category
- Amount
- Payment mode
- Note

After submission, the expense is saved into the CSV file.

### 2. Data Storage Module

The app checks whether `student_expenses.csv` exists. If the file exists, it loads the data. If it does not exist, the app creates an empty data structure with required columns.

### 3. Monthly Analytics Module

This module filters the expenses by selected month. It calculates:

- Total monthly spending
- Number of expenses
- Daily average spending
- Remaining budget
- Top spending category

### 4. Visualization Module

This module creates:

- Pie chart for category-wise spending
- Line chart for daily spending trend

### 5. Export Module

The user can download the selected month's expense data as a CSV file.

## Working of the Project

1. The user opens the Streamlit app.
2. The user enters an expense from the sidebar.
3. The app validates that the amount is greater than zero.
4. The expense is saved in `student_expenses.csv`.
5. The app loads all expenses using Pandas.
6. The selected month is filtered from the data.
7. Monthly analytics are calculated.
8. Charts are generated using Matplotlib.
9. Results are displayed on the Streamlit dashboard.

## Main Features

- User-friendly sidebar form
- Category selection
- Monthly budget input
- Automatic total calculation
- Budget remaining display
- Daily average calculation
- Top category detection
- Pie chart visualization
- Daily trend chart
- Expense history table
- CSV download option

## Data Fields

| Field | Description |
|---|---|
| date | Date of expense |
| category | Expense category |
| amount | Money spent |
| note | Short description of expense |
| payment_mode | Payment method used |

## Categories Used

- Food
- Transport
- Books
- Rent
- Entertainment
- Health
- Shopping
- Other

## Algorithm

1. Start the app.
2. Load existing CSV file or create an empty dataframe.
3. Accept expense details from the user.
4. Validate the entered amount.
5. Save the expense to CSV.
6. Convert date column into date format.
7. Filter records by selected month.
8. Group records by category for pie chart.
9. Group records by date for trend chart.
10. Calculate total, budget left, daily average, and top category.
11. Display analytics and charts.
12. Provide CSV download option.

## Sample Code Explanation

### Loading Expenses

The `load_expenses()` function loads data from `student_expenses.csv`. If the file does not exist, it creates an empty dataframe with the required columns.

### Saving Expenses

The `save_expense()` function adds a new expense to the existing dataframe and writes the updated data back to the CSV file.

### Monthly Filtering

The `build_month_frame()` function converts the date column into month format and filters records based on the selected month.

### Chart Generation

The `make_pie_chart()` function creates a category-wise pie chart. The `make_trend_chart()` function creates a daily spending trend chart.

## Output

The application displays:

- Total monthly spending
- Remaining budget
- Daily average spending
- Top category
- Budget progress bar
- Pie chart
- Daily trend chart
- Category scoreboard
- Recent expense log

## CO-PO Mapping

| Course Outcome | Program Outcome |
|---|---|
| CO1: Apply programming concepts to build a working application. | PO1: Engineering knowledge / computational thinking |
| CO2: Analyze student expense data using Python and Pandas. | PO2: Problem analysis |
| CO3: Design a user-friendly dashboard using Streamlit. | PO3: Design and development of solutions |
| CO4: Use Matplotlib charts for data visualization. | PO5: Modern tool usage |
| CO5: Promote responsible financial habits through technology. | PO6: Society and responsibility |

## SDG Alignment

### SDG 4: Quality Education

The project supports practical learning by applying programming, data analysis, and visualization concepts to a real-life student problem.

### SDG 8: Decent Work and Economic Growth

The project encourages budgeting, financial planning, and responsible money management, which are useful economic life skills.

### SDG 12: Responsible Consumption and Production

The project helps students identify unnecessary expenses and make more responsible consumption choices.

## Advantages

- Simple and easy to use
- Helps students manage expenses
- Provides visual analytics
- Uses CSV for simple data storage
- Can be expanded with more features
- Useful for academic demonstration

## Limitations

- Data is stored locally in a CSV file.
- It does not have user login or cloud backup.
- It is designed for single-user usage.
- Manual data entry is required.

## Future Scope

- Add user login system.
- Add database storage.
- Add weekly and yearly reports.
- Add custom categories.
- Add savings goal tracker.
- Add mobile-friendly deployment.
- Add cloud backup.
- Add expense prediction using machine learning.

## Conclusion

Campus Cashbook is a useful student expense tracking application that combines Python programming, data analysis, and visualization. It solves a practical problem by helping students record expenses and understand their spending behavior. The project demonstrates the use of Streamlit, Pandas, and Matplotlib in building an interactive data-driven application. It also promotes financial awareness and responsible consumption among students.


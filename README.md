# Campus Cashbook

Campus Cashbook is a creative expense tracker made for students. It helps track daily spending, understand monthly habits, and visualize where money is going through charts and analytics.

The project is available in two versions:

- `index.html`: A browser-based version that can be opened directly without installing anything.
- `first.py`: A Streamlit version built with Python, Pandas, and Matplotlib.

## Features

- Add daily expenses with date, category, amount, payment mode, and note.
- View monthly spending analytics.
- Track monthly budget and remaining balance.
- See the top spending category for the selected month.
- View average daily spending.
- Display category-wise spending using a pie chart.
- Display daily spending trends using a line chart.
- Show a category scoreboard with total and percentage share.
- View recent expense history.
- Export expenses as a CSV file.
- Import expenses from CSV or JSON in the browser version.
- Clear saved expenses when needed.

## Browser Version

The easiest version to use is `index.html`.

Open this file directly in a browser:

```text
index.html
```

No server, Python, or installation is required.

The browser version stores data using `localStorage`, which means the expenses stay saved in the same browser on the same computer. Users can export their data as CSV for backup.

## Streamlit Version

The Python version is available in `first.py`.

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the app:

```bash
streamlit run first.py
```

Then open:

```text
http://localhost:8501
```

The Streamlit version saves expenses in a CSV file named:

```text
student_expenses.csv
```

## Technologies Used

- HTML
- CSS
- JavaScript
- Browser localStorage
- Streamlit
- Pandas
- Matplotlib

## Expense Categories

The app includes common student spending categories:

- Food
- Transport
- Books
- Rent
- Entertainment
- Health
- Shopping
- Other

## Project Purpose

Students often spend small amounts every day without noticing how quickly they add up. Campus Cashbook makes those spending patterns visible. It gives a simple dashboard for tracking expenses, checking budget status, and understanding monthly habits through charts.

## Future Improvements

- Add dark and light theme switching.
- Add weekly analytics.
- Add custom categories.
- Add savings goals.
- Add password protection for privacy.
- Add cloud backup or database storage.


# Personal Expense Tracker

A GUI-based Python application built with **Streamlit** that helps users record, manage, and visualize their personal daily expenses. Data is stored locally in a CSV file and analyzed through interactive charts and budget tracking tools.

## Features

1. **Manage Expenses (Page 1)**
   - Add new expenses with Date, Category, Amount (€), and Description.
   - Input validation prevents saving entries with an empty description.
   - View all saved transactions in a sortable interactive table.
   - Delete individual records safely by row index.
2. **Analytics & Charts (Page 2)**
   - **Interactive Filtering:** Filter expenses by one or multiple categories from the sidebar.
   - **Budget Limit Alert:** Adjust a spending limit slider to receive real-time feedback (green status when within budget, red alert when exceeded).
   - **Key Metrics:** Displays Total Spent, Average Expense, and Transaction Count.
   - **Data Visualizations:** Interactive Plotly Donut/Pie Chart (spending by category) and Bar Chart (daily spending trend).
   - **Category Breakdown:** Summarized list of total spending per category.

## Project Structure & How Everything Connects

The codebase is organized into separate modules following the Separation of Concerns principle:

```text
personal-expense-tracker/
├── app.py                    # Main entry point: Streamlit GUI layout, sidebar navigation, user interaction
├── modules/
│   ├── __init__.py           # Marks the directory as a Python package
│   ├── data_handler.py       # Data layer: CSV initialization, reading, writing, deleting, and category totals
│   └── charts.py             # Visualization layer: builds interactive Plotly pie and bar charts
├── data/
│   └── expenses.csv          # Local CSV storage (auto-generated on first run)
├── requirements.txt          # External Python package dependencies
└── README.md                 # Project documentation
```

### How the Application Works
1. **User Interface (`app.py`):** Launches the Streamlit web app and renders a sidebar navigation menu (`Manage Expenses` and `Analytics & Charts`). Whenever a user submits a form, clicks a button, or adjusts a filter/slider, Streamlit reruns the script to update the view.
2. **Data Handling (`modules/data_handler.py`):** Called by `app.py` whenever data is read or modified. On startup, `init_data_file()` automatically creates the `data/` folder and `expenses.csv` if they do not exist. Functions `load_data()`, `add_expense()`, `delete_expense()`, and `calculate_category_totals()` manage all Pandas operations and CSV persistence.
3. **Visualization (`modules/charts.py`):** On the Analytics page, `app.py` filters the DataFrame according to the user's sidebar selection and passes it to `create_category_pie_chart()` and `create_daily_bar_chart()`. These return interactive Plotly figures that `app.py` renders in the browser.

## Technologies Used

| Technology | Role in Application |
| :--- | :--- |
| **Python 3** | Core programming language for application logic and modular architecture. |
| **Streamlit** | Builds the graphical user interface (GUI), multi-page sidebar navigation, forms, metrics, filters, and sliders. |
| **Pandas** | Handles tabular data (`DataFrame`), CSV file reading/writing, data type cleaning, filtering, and grouping. |
| **Plotly (`plotly.express`)** | Generates interactive visualizations (category pie chart and daily spending bar chart). |
| **os** *(built-in)* | Creates directories and constructs cross-platform file paths (`os.path.join`) compatible with Windows, macOS, and Linux. |
| **datetime** *(built-in)* | Provides the current system date as the default value in the expense entry form. |

## Installation Instructions (Windows 11 / macOS / Linux)

### Prerequisites
- Python **3.9 or higher** installed with `pip`.

### Steps
1. **Clone or download the repository:**
   ```bash
   git clone <YOUR-GITHUB-REPO-URL>
   cd personal-expense-tracker
   ```
2. **Install the required libraries:**
   ```bash
   pip install -r requirements.txt
   ```
   *(On Windows 11, if `pip` is not recognized in your PATH, run `py -m pip install -r requirements.txt` instead.)*
3. **Run the application:**
   ```bash
   streamlit run app.py
   ```
   *(Alternative on Windows 11: `py -m streamlit run app.py`)*
4. Your default web browser will automatically open at `http://localhost:8501`.

## Basic Usage

1. **Add an Expense:** Stay on **Manage Expenses**, choose a date and category, enter an amount and description, then click **Add Expense**. The transaction appears immediately in the **Expense History** table below.
2. **Delete an Expense:** Check the index number on the left side of the **Expense History** table, enter that number under **Delete a Record**, and click **Delete Selected Row**.
3. **Analyze & Visualize:** Select **Analytics & Charts** in the left **Navigation** sidebar.
   - Use **Filter by Category** to include or exclude specific categories.
   - Drag the **Set Spending Limit (€)** slider to test the budget alert banner.
   - Hover over the Pie Chart and Bar Chart to inspect exact values.

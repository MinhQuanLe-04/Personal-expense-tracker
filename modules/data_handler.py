import os
import pandas as pd

DATA_DIR = "data"
FILE_PATH = os.path.join(DATA_DIR, "expenses.csv")
COLUMNS = ["Date", "Category", "Description", "Amount"]

def init_data_file():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)
    if not os.path.exists(FILE_PATH):
        df = pd.DataFrame(columns=COLUMNS)
        df.to_csv(FILE_PATH, index=False)

def load_data():
    init_data_file()
    df = pd.read_csv(FILE_PATH)
    if not df.empty:
        df["Date"] = pd.to_datetime(df["Date"]).dt.date
        df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0.0)
    return df

def add_expense(date, category, description, amount):
    df = load_data()
    new_row = pd.DataFrame([{
        "Date": date,
        "Category": category,
        "Description": description,
        "Amount": float(amount)
    }])
    if df.empty:
        df = new_row
    else:
        df = pd.concat([df, new_row], ignore_index=True)
    df.to_csv(FILE_PATH, index=False)

def delete_expense(row_index):
    df = load_data()
    if 0 <= row_index < len(df):
        df = df.drop(index=row_index).reset_index(drop=True)
        df.to_csv(FILE_PATH, index=False)

def calculate_category_totals(df):
    totals = {}
    for _, row in df.iterrows():
        cat = row["Category"]
        amt = row["Amount"]
        if cat in totals:
            totals[cat] += amt
        else:
            totals[cat] = amt
    return totals
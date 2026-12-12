import datetime
import streamlit as st
from modules.data_handler import (
    load_data,
    add_expense,
    delete_expense,
    calculate_category_totals
)
from modules.charts import create_category_pie_chart, create_daily_bar_chart

st.set_page_config(page_title="Personal Expense Tracker", page_icon="💰", layout="wide")

CATEGORIES = ["Food", "Transport", "Housing", "Study", "Entertainment", "Other"]

def show_manage_page():
    st.title("💰 Manage Expenses")
    st.write("Add new expenses and review or remove existing records.")

    with st.form("expense_form", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            exp_date = st.date_input("Date", value=datetime.date.today())
            category = st.selectbox("Category", CATEGORIES)
        with col2:
            amount = st.number_input("Amount (€)", min_value=0.01, step=1.0, format="%.2f")
            description = st.text_input("Description", placeholder="e.g., Grocery shopping")

        submitted = st.form_submit_button("Add Expense")
        if submitted:
            if description.strip() == "":
                st.warning("Please enter a description before saving.")
            else:
                add_expense(exp_date, category, description.strip(), amount)
                st.success("Expense added successfully!")
                st.rerun()

    st.divider()
    st.subheader("Expense History")
    df = load_data()

    if df.empty:
        st.info("No expenses recorded yet. Use the form above to add one.")
    else:
        st.dataframe(df, use_container_width=True)

        st.subheader("Delete a Record")
        row_to_delete = st.number_input(
            "Enter the row index to delete",
            min_value=0,
            max_value=len(df) - 1,
            step=1
        )
        if st.button("Delete Selected Row"):
            delete_expense(int(row_to_delete))
            st.success(f"Deleted row {int(row_to_delete)}.")
            st.rerun()

def show_analytics_page():
    st.title("📊 Expense Analytics")
    df = load_data()

    if df.empty:
        st.info("No data available to visualize. Please add some expenses first.")
        return

    st.sidebar.header("Filter Options")
    selected_categories = st.sidebar.multiselect(
        "Filter by Category",
        options=CATEGORIES,
        default=CATEGORIES
    )
    monthly_budget = st.sidebar.slider(
        "Set Spending Limit (€)",
        min_value=50,
        max_value=3000,
        value=500,
        step=50
    )

    filtered_df = df[df["Category"].isin(selected_categories)]

    if filtered_df.empty:
        st.warning("No expenses match the selected filters.")
        return

    total_spent = filtered_df["Amount"].sum()
    avg_spent = filtered_df["Amount"].mean()
    tx_count = len(filtered_df)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Spent", f"€{total_spent:.2f}")
    col2.metric("Average Expense", f"€{avg_spent:.2f}")
    col3.metric("Transactions", tx_count)

    if total_spent > monthly_budget:
        over_amount = total_spent - monthly_budget
        st.error(f"⚠️ Budget Alert! You exceeded your limit by €{over_amount:.2f}.")
    else:
        remaining = monthly_budget - total_spent
        st.success(f"✅ Within Budget! You have €{remaining:.2f} remaining.")

    st.divider()

    chart_col1, chart_col2 = st.columns(2)
    with chart_col1:
        pie_fig = create_category_pie_chart(filtered_df)
        st.plotly_chart(pie_fig, use_container_width=True)
    with chart_col2:
        bar_fig = create_daily_bar_chart(filtered_df)
        st.plotly_chart(bar_fig, use_container_width=True)

    st.subheader("Category Breakdown")
    totals_dict = calculate_category_totals(filtered_df)
    for cat, total in totals_dict.items():
        st.write(f"- **{cat}**: €{total:.2f}")

def main():
    st.sidebar.title("Navigation")
    page = st.sidebar.radio("Go to", ["Manage Expenses", "Analytics & Charts"])

    if page == "Manage Expenses":
        show_manage_page()
    else:
        show_analytics_page()

if __name__ == "__main__":
    main()
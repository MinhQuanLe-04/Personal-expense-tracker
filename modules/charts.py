import plotly.express as px

def create_category_pie_chart(df):
    category_sum = df.groupby("Category", as_index=False)["Amount"].sum()
    fig = px.pie(
        category_sum,
        names="Category",
        values="Amount",
        title="Expenses by Category",
        hole=0.3
    )
    return fig

def create_daily_bar_chart(df):
    daily_sum = df.groupby("Date", as_index=False)["Amount"].sum()
    daily_sum = daily_sum.sort_values("Date")
    fig = px.bar(
        daily_sum,
        x="Date",
        y="Amount",
        title="Daily Spending Trend",
        labels={"Amount": "Amount (€)", "Date": "Date"}
    )
    return fig
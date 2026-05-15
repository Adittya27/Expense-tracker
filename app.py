import streamlit as st
from payment import ExpenseTracker

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

if "tracker" not in st.session_state:
    st.session_state.tracker = ExpenseTracker()

tracker = st.session_state.tracker

st.sidebar.title("Expense Tracker")

menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Home",
        "Add Income",
        "Add Expense",
        "View Transactions",
        "Summary"
    ]
)

# ---------------- HOME PAGE ---------------- #

if menu == "Home":

    st.title("💰 Personal Expense Tracker")

    st.write("""
    This project helps users manage their income and expenses.
    
    Features:
    - Add Income
    - Add Expense
    - View Transactions
    - View Financial Summary
    - Category-wise Expense Summary
    """)

# ---------------- ADD INCOME ---------------- #

elif menu == "Add Income":

    st.title("➕ Add Income")

    category = st.text_input("Enter Income Source")

    amount = st.number_input(
        "Enter Amount",
        min_value=1
    )

    date = st.date_input("Select Date")

    description = st.text_area("Enter Description")

    if st.button("Add Income"):

        tracker.add_income(
            category,
            amount,
            str(date),
            description
        )

        st.success("Income Added Successfully")

# ---------------- ADD EXPENSE ---------------- #

elif menu == "Add Expense":

    st.title("➖ Add Expense")

    category = st.selectbox(
        "Select Expense Category",
        [
            "Food",
            "Travel",
            "Bills",
            "Shopping",
            "Education",
            "Medical",
            "Others"
        ]
    )

    amount = st.number_input(
        "Enter Amount",
        min_value=1
    )

    date = st.date_input("Select Date")

    description = st.text_area("Enter Description")

    if st.button("Add Expense"):

        tracker.add_expense(
            category,
            amount,
            str(date),
            description
        )

        st.success("Expense Added Successfully")

# ---------------- VIEW TRANSACTIONS ---------------- #

elif menu == "View Transactions":

    st.title("📋 Transaction History")

    transactions = tracker.view_transactions()

    if len(transactions) == 0:

        st.warning("No Transactions Available")

    else:

        for transaction in transactions:

            st.write("--------------------------------------------------")

            st.write(f"Type : {transaction['type']}")

            st.write(f"Category : {transaction['category']}")

            st.write(f"Amount : ₹ {transaction['amount']}")

            st.write(f"Date : {transaction['date']}")

            st.write(f"Description : {transaction['description']}")

# ---------------- SUMMARY ---------------- #

elif menu == "Summary":

    st.title("📊 Financial Summary")

    total_income = tracker.total_income()

    total_expense = tracker.total_expense()

    balance = tracker.balance()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Income",
        f"₹ {total_income}"
    )

    col2.metric(
        "Total Expense",
        f"₹ {total_expense}"
    )

    col3.metric(
        "Remaining Balance",
        f"₹ {balance}"
    )

    st.subheader("Category-wise Expense Summary")

    summary = tracker.category_summary()

    if len(summary) == 0:

        st.info("No Expense Data Available")

    else:

        for category, amount in summary.items():

            st.write(f"{category} : ₹ {amount}")
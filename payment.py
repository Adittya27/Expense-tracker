import streamlit as st
# Session State
if "transactions" not in st.session_state:
    st.session_state.transactions = []

# Sidebar Navigation
page = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Add Income",
        "Add Expense",
        "View Transactions",
        "Summary",
        "Category-wise Expense"
    ]
)

# Home Page
if page == "Home":
    st.title("Personal Expense Tracker")
    st.write("""
    This application helps users:
    - Add income
    - Add expenses
    - View transaction history
    - Calculate balance
    - Understand category-wise spending
    """)

# Add Income Page
elif page == "Add Income":
    st.title("Add Income")
    category = st.text_input(
        "Enter Income Category",
        placeholder="eg: Salary"
    )
    amount = st.number_input(
        "Enter Amount",
        min_value=0
    )
    date = st.date_input("Select Date")
    description = st.text_area(
        "Enter Description"
    )
    if st.button("Add Income"):
        if amount > 0:
            st.session_state.transactions.append({
                "type": "Income",
                "category": category,
                "amount": amount,
                "date": str(date),
                "description": description
            })
            st.success("Income Added Successfully")
        else:
            st.error("Amount should be greater than zero")


# Add Expense Page
elif page == "Add Expense":
    st.title("Add Expense")
    category = st.selectbox(
        "Select Expense Category",
        [
            "Food",
            "Travel",
            "Shopping",
            "Bills",
            "Education",
            "Medical",
            "Others"
        ]
    )
    amount = st.number_input(
        "Enter Amount",
        min_value=0
    )
    date = st.date_input("Select Date")
    description = st.text_area(
        "Enter Description"
    )
    if st.button("Add Expense"):
        if amount > 0:
            st.session_state.transactions.append({
                "type": "Expense",
                "category": category,
                "amount": amount,
                "date": str(date),
                "description": description
            })
            st.success("Expense Added Successfully")
        else:
            st.error("Amount should be greater than zero")


# View Transactions
elif page == "View Transactions":
    st.title("Transaction History")
    if len(st.session_state.transactions) == 0:
        st.warning("No Transactions Available")
    else:
        for transaction in st.session_state.transactions:
            st.write("------------")
            st.write(f"Type : {transaction['type']}")
            st.write(f"Category : {transaction['category']}")
            st.write(f"Amount : {transaction['amount']}")
            st.write(f"Date : {transaction['date']}")
            st.write(f"Description : {transaction['description']}")


# Summary Page
elif page == "Summary":
    st.title("Financial Summary")
    total_income = 0
    total_expense = 0

    for transaction in st.session_state.transactions:
        if transaction["type"] == "Income":
            total_income += transaction["amount"]
        elif transaction["type"] == "Expense":
            total_expense += transaction["amount"]

    balance = total_income - total_expense
    st.subheader("Summary")
    st.write(f"Total Income : ₹ {total_income}")
    st.write(f"Total Expense : ₹ {total_expense}")
    st.write(f"Remaining Balance : ₹ {balance}")


# Category-wise Expense
elif page == "Category-wise Expense":
    st.title("Category-wise Expense Summary")
    category_summary = {}
    for transaction in st.session_state.transactions:
        if transaction["type"] == "Expense":
            category = transaction["category"]
            if category in category_summary:
                category_summary[category] += transaction["amount"]
            else:
                category_summary[category] = transaction["amount"]
    if len(category_summary) == 0:
        st.warning("No Expense Transactions Available")
    else:
        for category, amount in category_summary.items():
            st.write(f"{category} : ₹ {amount}")

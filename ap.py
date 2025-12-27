# app.py
import bank_oop

import streamlit as st
from bank_oop import BankAccount

st.set_page_config(page_title="Bank Management System")

st.title("🏦 Bank Management System ")

# In‑memory accounts storage: {account_number: BankAccount object}
if "accounts" not in st.session_state:
    st.session_state.accounts = {}

menu = st.selectbox(
    "Select Operation",
    ["Create Account", "Deposit Amount", "Withdraw Amount", "Check Balance", "Delete Account"]
)

st.write("---")

# Create Account
if menu == "Create Account":
    name = st.text_input("Account Holder Name")
    initial_balance = st.number_input("Initial Balance", min_value=0.0, step=100.0)

    if st.button("Create Account"):
        if name.strip() == "":
            st.error("Please enter account holder name.")
        else:
            acc = BankAccount(name, initial_balance)
            st.session_state.accounts[acc.account_number] = acc
            st.success(f"Account created successfully! Account Number: {acc.account_number}")

# Deposit Amount
elif menu == "Deposit Amount":
    acc_no = st.number_input("Enter Account Number", step=1, format="%d")
    amount = st.number_input("Deposit Amount", min_value=0.0, step=100.0)

    if st.button("Deposit"):
        acc = st.session_state.accounts.get(int(acc_no))
        if acc is None:
            st.error("Account not found.")
        else:
            ok, msg = acc.deposit(amount)
            if ok:
                st.success(msg)
                st.info(f"New Balance: {acc.balance}")
            else:
                st.error(msg)

# Withdraw Amount
elif menu == "Withdraw Amount":
    acc_no = st.number_input("Enter Account Number", step=1, format="%d")
    amount = st.number_input("Withdraw Amount", min_value=0.0, step=100.0)

    if st.button("Withdraw"):
        acc = st.session_state.accounts.get(int(acc_no))
        if acc is None:
            st.error("Account not found.")
        else:
            ok, msg = acc.withdraw(amount)
            if ok:
                st.success(msg)
                st.info(f"New Balance: {acc.balance}")
            else:
                st.error(msg)

# Check Balance
elif menu == "Check Balance":
    acc_no = st.number_input("Enter Account Number", step=1, format="%d")

    if st.button("Check"):
        acc = st.session_state.accounts.get(int(acc_no))
        if acc is None:
            st.error("Account not found.")
        else:
            details = acc.get_details()
            st.success("Account Found!")
            st.write(f"**Name:** {details['name']}")
            st.write(f"**Account Number:** {details['account_number']}")
            st.write(f"**Balance:** {details['balance']}")

# Delete Account
elif menu == "Delete Account":
    acc_no = st.number_input("Enter Account Number", step=1, format="%d")

    if st.button("Delete"):
        acc_no_int = int(acc_no)
        if acc_no_int in st.session_state.accounts:
            del st.session_state.accounts[acc_no_int]
            st.success("Account deleted successfully.")
        else:
            st.error("Account not found.")

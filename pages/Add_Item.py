import streamlit as st
from database import add_item, init_db

# --- Ensure user is logged in ---
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Please log in first.")
    st.stop()

# --- Initialize DB ---
init_db()

st.title("➕ Add New Inventory Item")

with st.form("add_item_form"):
    name = st.text_input("Item Name")
    category = st.text_input("Category")
    quantity = st.number_input("Quantity", min_value=0, step=1)
    unit_price = st.number_input("Unit Price", min_value=0.0, step=0.01)
    description = st.text_area("Description (optional)")

    submitted = st.form_submit_button("Add Item")

    if submitted:
        if name and quantity > 0:
            add_item(name, category, quantity, unit_price, description)
            st.success(f"✅ '{name}' added successfully!")
        else:
            st.error("Please fill in the item name and quantity.")

import streamlit as st
import pandas as pd
from database import view_items, update_item, delete_item

# --- Check Login ---
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Please log in first.")
    st.stop()

st.title("✏️ Edit / Delete Items")

# --- Load Items ---
data = view_items()
if not data:
    st.info("No items available to edit or delete.")
    st.stop()

df = pd.DataFrame(data, columns=["ID", "Name", "Category", "Quantity", "Unit Price", "Description"])

# --- Select Item ---
selected_id = st.selectbox("Select an item to edit:", df["ID"], format_func=lambda x: df.loc[df["ID"] == x, "Name"].iloc[0])

item = df[df["ID"] == selected_id].iloc[0]

# --- Editable Fields ---
with st.form("edit_item_form"):
    name = st.text_input("Item Name", item["Name"])
    category = st.text_input("Category", item["Category"])
    quantity = st.number_input("Quantity", min_value=0, value=int(item["Quantity"]), step=1)
    unit_price = st.number_input("Unit Price", min_value=0.0, value=float(item["Unit Price"]), step=0.01)
    description = st.text_area("Description", item["Description"])

    col1, col2 = st.columns(2)
    with col1:
        update_btn = st.form_submit_button("✅ Update Item")
    with col2:
        delete_btn = st.form_submit_button("🗑️ Delete Item")

    if update_btn:
        update_item(selected_id, name, category, quantity, unit_price, description)
        st.success(f"Item '{name}' updated successfully!")
        st.experimental_rerun()

    if delete_btn:
        delete_item(selected_id)
        st.warning(f"Item '{item['Name']}' deleted.")
        st.experimental_rerun()

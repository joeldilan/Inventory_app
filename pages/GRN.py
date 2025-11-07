import streamlit as st
import pandas as pd
from datetime import date
from database import view_items, add_grn, init_transactions_db, view_grn

# --- Login check ---
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Please log in first.")
    st.stop()

init_transactions_db()

st.title("📥 Goods Received Note (GRN)")

items = view_items()
if not items:
    st.info("No items in inventory. Add items first.")
    st.stop()

df = pd.DataFrame(items, columns=["ID", "Name", "Category", "Quantity", "Unit Price", "Description"])

with st.form("grn_form"):
    item_name = st.selectbox("Select Item", df["Name"])
    item_id = int(df.loc[df["Name"] == item_name, "ID"].iloc[0])
    qty = st.number_input("Received Quantity", min_value=1, step=1)
    supplier = st.text_input("Supplier Name")
    remarks = st.text_area("Remarks (optional)")
    today = st.date_input("Date", date.today())

    submitted = st.form_submit_button("Add GRN")
    if submitted:
        add_grn(item_id, qty, supplier, remarks, str(today))
        st.success(f"✅ GRN recorded for {item_name} (+{qty})")

st.subheader("Recent GRN Records")
data = view_grn()
if data:
    df2 = pd.DataFrame(data, columns=["ID", "Date", "Item", "Quantity", "Supplier", "Remarks"])
    st.dataframe(df2, use_container_width=True)
else:
    st.info("No GRN records yet.")

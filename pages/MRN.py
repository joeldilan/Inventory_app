import streamlit as st
import pandas as pd
from datetime import date
from database import view_items, add_mrn, init_transactions_db, view_mrn

# --- Login check ---
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Please log in first.")
    st.stop()

init_transactions_db()

st.title("📤 Material Requisition Note (MRN)")

items = view_items()
if not items:
    st.info("No items in inventory. Add items first.")
    st.stop()

df = pd.DataFrame(items, columns=["ID", "Name", "Category", "Quantity", "Unit Price", "Description"])

with st.form("mrn_form"):
    item_name = st.selectbox("Select Item", df["Name"])
    item_id = int(df.loc[df["Name"] == item_name, "ID"].iloc[0])
    current_qty = int(df.loc[df["Name"] == item_name, "Quantity"].iloc[0])
    qty = st.number_input(f"Issue Quantity (Available: {current_qty})", min_value=1, step=1, max_value=current_qty)
    department = st.text_input("Department / Requested By")
    remarks = st.text_area("Remarks (optional)")
    today = st.date_input("Date", date.today())

    submitted = st.form_submit_button("Add MRN")
    if submitted:
        success = add_mrn(item_id, qty, department, remarks, str(today))
        if success:
            st.success(f"✅ MRN recorded for {item_name} (-{qty})")
        else:
            st.error("❌ Not enough stock for this issue.")

st.subheader("Recent MRN Records")
data = view_mrn()
if data:
    df2 = pd.DataFrame(data, columns=["ID", "Date", "Item", "Quantity", "Department", "Remarks"])
    st.dataframe(df2, use_container_width=True)
else:
    st.info("No MRN records yet.")

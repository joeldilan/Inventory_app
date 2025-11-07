import streamlit as st
import pandas as pd
from database import view_items

# --- Check Login ---
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Please log in first.")
    st.stop()

st.title("📦 View Inventory")

data = view_items()
if data:
    df = pd.DataFrame(data, columns=["ID", "Name", "Category", "Quantity", "Unit Price", "Description"])
    st.dataframe(df, use_container_width=True)
else:
    st.info("No items found. Add some items first!")

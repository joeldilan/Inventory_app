import streamlit as st

# Redirect if not logged in
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.warning("Please log in first.")
    st.stop()

st.title("📊 Inventory Dashboard")
st.write(f"Welcome, **{st.session_state['username']}** 👋")

# Logout button
if st.button("Logout"):
    st.session_state["logged_in"] = False
    st.experimental_rerun()

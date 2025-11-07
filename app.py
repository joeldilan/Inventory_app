import streamlit as st

# --- Sample user credentials (you can expand this or load from a file) ---
USER_CREDENTIALS = {
    "admin": "1234",
    "joel": "pass123"
}

# --- Page Config ---
st.set_page_config(page_title="Inventory Login", page_icon="📦", layout="centered")

# --- App Title ---
st.title("📦 Inventory Management System")
st.subheader("Login to continue")

# --- Login Form ---
username = st.text_input("Username")
password = st.text_input("Password", type="password")

# --- Authentication Logic ---
if st.button("Login"):
    if username in USER_CREDENTIALS and USER_CREDENTIALS[username] == password:
        st.session_state["logged_in"] = True
        st.session_state["username"] = username
        st.success(f"✅ Logged in as {username}")
        st.switch_page("pages/Dashboard.py")  # We'll create this page next
    else:
        st.error("❌ Invalid username or password")

# --- If already logged in ---
if "logged_in" in st.session_state and st.session_state["logged_in"]:
    st.info(f"You are already logged in as {st.session_state['username']}")

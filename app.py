import streamlit as st
from utils.employee_loader import validate_employee
st.set_page_config(page_title="Bank Advisory Platform", layout="centered")

# Session routing
if "page" not in st.session_state:
    st.session_state.page = "home"

# ---------------- FRONT PAGE ----------------
if st.session_state.page == "home":
    st.title("🏦 Intelligent Banking Advisory Platform")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("👔 Relationship Manager")
        st.write("Access customer profiles, suitability checks, and advisory outputs.")
        if st.button("RM Login"):
            st.session_state.page = "rm_login"
            st.rerun()

    with col2:
        st.subheader("👤 Customer Assistant")
        st.write("Get personalized financial advice based on your goals.")
        if st.button("Customer Assistant"):
            st.session_state.page = "customer"
            st.rerun()

# ---------------- RM LOGIN PAGE ----------------
elif st.session_state.page == "rm_login":
    st.title("🔐 RM Login")

    emp_id = st.text_input("Employee ID")
    pin = st.text_input("Secret PIN", type="password")

    if st.button("Login"):
        employee = validate_employee(emp_id, pin)

        if employee:
            st.session_state.page = "rm_portal"
            st.session_state.rm_id = employee["employee_id"]
            st.session_state.rm_name = employee["name"]
            st.rerun()
        else:
            st.error("Invalid Employee ID or PIN")

    if st.button("⬅ Back"):
        st.session_state.page = "home"
        st.rerun()

# ---------------- RM PORTAL ----------------
elif st.session_state.page == "rm_portal":
    import rm_portal
    rm_portal.render()

# ---------------- CUSTOMER ASSISTANT ----------------
elif st.session_state.page == "customer":
    import customer_assistant
    customer_assistant.render()

import streamlit as st
import pandas as pd

from agents.profiler import profile_customer
from agents.suitability_agent import suggest_product
from agents.guardrail_agent import risk_flags
from rag.policy_retriever import retrieve_context
from llm import generate_response
from utils.activity_logger import log_activity
from utils.notifier import send_email, send_whatsapp


def render():
    # ---------------- HEADER ----------------
    rm_name = st.session_state.get("rm_name", "Relationship Manager")
    st.title(f"👔 Welcome {rm_name}")
    st.markdown("---")

    # ---------------- LOAD DATA ----------------
    df = pd.read_excel("data/customers.xlsx")

    customer_id = st.selectbox("Select Customer", df["customer_id"])
    customer = df[df["customer_id"] == customer_id].iloc[0]

    goal = st.text_input("Customer Financial Goal")

    # ---------------- GENERATE ADVISORY ----------------
    if st.button("Generate Advisory"):
        log_activity(
            employee_id=st.session_state.rm_id,
            action="Generated advisory",
            customer_id=customer_id
        )

        st.subheader("Customer Profile Summary")
        customer_profile = profile_customer(customer)
        st.write(customer_profile)

        product = suggest_product(customer)
        st.subheader("Suggested Product")
        st.write(product)

        st.subheader("Risk Flags & Disclaimers")
        flags = risk_flags(customer, product)
        if flags:
            for f in flags:
                st.error(f)
        else:
            st.success("No major risk flags identified")

        # ----------- POLICY RETRIEVAL (RAG) -----------
        policies = retrieve_context(goal)

        # ----------- FINAL ADVISORY (GROQ) -----------
        advisory = generate_response(
            goal=goal,
            customer_profile=customer_profile,
            product=product
        )

        st.subheader("Final Advisory Output")
        st.write(advisory)

        # Store for sending
        st.session_state.last_advisory = advisory

    # ---------------- SEND ADVISORY ----------------
    if "last_advisory" in st.session_state:
        st.markdown("---")
        st.subheader("Send Advisory to Customer")

        email = st.text_input("Customer Email")

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Send via Email"):
                send_email(email, st.session_state.last_advisory)
                st.success("Advisory sent via Email")

        with col2:
            if st.button("Send via WhatsApp"):
                send_whatsapp(st.session_state.last_advisory)
                st.success("Advisory sent via WhatsApp")

    # ---------------- LOGOUT ----------------
    st.markdown("---")
    if st.button("⬅ Logout"):
        log_activity(
            employee_id=st.session_state.rm_id,
            action="Logged out"
        )
        st.session_state.page = "home"
        st.rerun()

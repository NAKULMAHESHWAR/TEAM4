def main():
    import os
    import streamlit as st
    import pandas as pd
    import pdfplumber
    from dotenv import load_dotenv
    from groq import Groq

    load_dotenv()

    # ================= HEADER =================
    st.title("🏦 AI Customer Advisory Assistant")
    st.caption("Goal-based • Policy-grounded (RAG) • Compliance-safe • Responsible AI")

    # ================= SIDEBAR =================
    with st.sidebar:
        st.subheader("ℹ️ Investor Education")

        with st.expander("What is Risk Appetite?"):
            st.markdown("""
**Risk Appetite** refers to how much uncertainty or fluctuation in investment value
a customer is comfortable with.

**Low Risk Appetite**
- Capital protection focus  
- Low volatility  

**Medium Risk Appetite**
- Balanced growth and stability  

**High Risk Appetite**
- Long-term growth focus  

📌 Low risk does not mean zero risk.
""")

        with st.expander("What is Investment Horizon?"):
            st.markdown("""
**Investment Horizon** is the time you plan to stay invested.

**Short Term**: < 3 years  
**Medium Term**: 3–7 years  
**Long Term**: > 7 years  
""")

    # ================= LOAD POLICIES =================
    @st.cache_resource
    def load_policies():
        policies = []
        for file in os.listdir("policies"):
            if file.lower().endswith(".pdf"):
                path = os.path.join("policies", file)
                with pdfplumber.open(path) as pdf:
                    text = ""
                    for page in pdf.pages:
                        if page.extract_text():
                            text += page.extract_text() + "\n"

                policies.append({
                    "name": file,
                    "content": text
                })
        return policies

    policies = load_policies()

    # ================= LOAD CUSTOMER DATA =================
    customers = pd.read_excel("data/customers.xlsx")

    # normalize columns + values (IMPORTANT)
    customers.columns = customers.columns.str.strip().str.lower()
    customers["name"] = customers["name"].astype(str).str.strip().str.lower()
    customers["password"] = customers["password"].astype(str).str.strip()

    # ================= CUSTOMER TYPE =================
    st.subheader("👤 Customer Type")
    customer_type = st.radio("Select", ["New Customer", "Existing Customer"])

    customer_profile = ""
    goal = risk = horizon = ""
    amount = 0

    # ================= EXISTING CUSTOMER =================
    if customer_type == "Existing Customer":
        st.subheader("🔐 Existing Customer Login")
        name = st.text_input("Customer Name")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            row = customers[
                (customers["name"] == name.strip().lower()) &
                (customers["password"] == password.strip())
            ]

            if not row.empty:
                st.session_state.customer_row = row.iloc[0]
                st.success("Authentication successful")
            else:
                st.error("Invalid credentials")

        if "customer_row" in st.session_state:
            row = st.session_state.customer_row

            goal = st.selectbox("Financial Goal", ["Education", "Retirement", "Wealth"])
            risk = st.selectbox("Risk Appetite", ["Low", "Medium", "High"])
            horizon = st.selectbox("Investment Horizon", ["Short", "Medium", "Long"])
            amount = st.number_input("Planned Investment Amount", min_value=1000)

            customer_profile = f"""
Existing Customer:
Age: {row.age}
Income: {row.income}
Savings: {row.savings}

Goal: {goal}
Risk: {risk}
Horizon: {horizon}
Amount: {amount}
"""

    # ================= NEW CUSTOMER =================
    if customer_type == "New Customer":
        st.subheader("🆕 New Customer Advisory")

        goal = st.selectbox("Financial Goal", ["Education", "Retirement", "Wealth"])
        risk = st.selectbox("Risk Appetite", ["Low", "Medium", "High"])
        horizon = st.selectbox("Investment Horizon", ["Short", "Medium", "Long"])
        amount = st.number_input("Planned Investment Amount", min_value=1000)

        customer_profile = f"""
New Customer:
Goal: {goal}
Risk: {risk}
Horizon: {horizon}
Amount: {amount}
"""

    # ================= GENERATE ADVISORY =================
    if st.button("📌 Generate Advisory") and customer_profile:
        with st.spinner("Generating policy-grounded advisory..."):

            relevant_policy_text = ""
            used_policies = []

            for p in policies:
                if goal.lower() in p["content"].lower():
                    relevant_policy_text += p["content"][:2000]
                    used_policies.append(p["name"])

            client = Groq(api_key=os.getenv("GROQ_API_KEY"))

            prompt = f"""
You are a Responsible Banking Advisory Assistant.

Rules:
- Use only the provided policy text
- No guarantees
- No execution advice
- Explain risks clearly
- Be SEBI compliant

Customer Profile:
{customer_profile}

Policy Text:
{relevant_policy_text}

Provide:
1. Personalized Advisory
2. Explanation
3. Risks & Limitations
4. Policies Referenced
"""

            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2
            )

            final = response.choices[0].message.content

        st.subheader("📌 Personalized Advisory Guidance")
        st.write(final)

        # ================= POLICY DOWNLOAD =================
        st.subheader("📄 Policies Referenced")
        for p in set(used_policies):
            path = os.path.join("policies", p)
            with open(path, "rb") as f:
                st.download_button(
                    f"⬇ Download {p}",
                    data=f,
                    file_name=p,
                    mime="application/pdf"
                )


def render():
    main()

import os
import pdfplumber

POLICY_DIR = "policies"

def load_policies():
    policies = []

    for file in os.listdir(POLICY_DIR):
        if file.endswith(".pdf"):
            path = os.path.join(POLICY_DIR, file)
            with pdfplumber.open(path) as pdf:
                text = ""
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"

            policies.append({
                "policy_name": file,
                "content": text.lower()
            })

    return policies

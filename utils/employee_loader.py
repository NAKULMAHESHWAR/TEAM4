import pandas as pd

EMPLOYEE_FILE = "data/employees.xlsx"

def validate_employee(emp_id: str, pin: str):
    df = pd.read_excel(EMPLOYEE_FILE)

    match = df[
        (df["employee_id"] == emp_id) &
        (df["secret_pin"].astype(str) == str(pin))
    ]

    if not match.empty:
        return match.iloc[0].to_dict()

    return None

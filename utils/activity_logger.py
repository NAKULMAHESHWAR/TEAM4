import pandas as pd
from datetime import datetime
import os

LOG_FILE = "data/rm_activity_log.xlsx"

def log_activity(employee_id, action, customer_id=None):
    entry = {
        "employee_id": employee_id,
        "action": action,
        "customer_id": customer_id,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    if os.path.exists(LOG_FILE):
        df = pd.read_excel(LOG_FILE)
        df = pd.concat([df, pd.DataFrame([entry])], ignore_index=True)
    else:
        df = pd.DataFrame([entry])

    df.to_excel(LOG_FILE, index=False)

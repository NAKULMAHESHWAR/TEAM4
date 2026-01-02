import pandas as pd
import uuid
import random
from datetime import datetime

def generate_customers():
    customers = []
    for i in range(50):
        customers.append({
            "customer_id": str(uuid.uuid4()),
            "name": f"Customer_{i+1}",
            "age": random.randint(25, 60),
            "gender": random.choice(["Male", "Female"]),
            "marital_status": random.choice(["Single", "Married"]),
            "income": random.randint(400000, 3000000),
            "savings": random.randint(50000, 2000000),
            "city": random.choice(["Mumbai", "Delhi", "Bangalore", "Pune"]),
            "occupation": random.choice(["IT", "Business", "Govt", "Private"]),
            "risk_profile": random.choice(["Low", "Medium", "High"]),
            "created_at": datetime.now()
        })

    pd.DataFrame(customers).to_excel("data/customers.xlsx", index=False)

generate_customers()

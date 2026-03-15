import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()

records = 100

data = {
    "Customer_ID": range(1001, 1001 + records),
    "Name": [fake.name() for _ in range(records)],
    "Age": np.random.randint(18, 60, records),
    "City": np.random.choice(["Lahore","Karachi","Islamabad","Rawalpindi"], records),
    "Purchase_Amount": np.random.randint(2000, 10000, records)
}

df = pd.DataFrame(data)

print(df.head())

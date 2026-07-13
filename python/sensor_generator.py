import random
import pandas as pd
from datetime import datetime
containers = [
    "C001",
    "C002",
    "C003",
    "C004",
    "C005"
]
products = [
    "Mango",
    "Apple",
    "Banana",
    "Orange",
    "Avocado"
]
locations = [
    "Odisha",
    "Raipur",
    "Nagpur",
    "Mumbai"
]
record = {
    "Container": random.choice(containers),
    "Product": random.choice(products),
    "Temperature": round(random.uniform(4, 12), 2),
    "Humidity": random.randint(40, 90),
    "Location": random.choice(locations),
    "Timestamp": datetime.now()
}
print(record)



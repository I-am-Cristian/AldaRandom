import random
import pandas as pd
import numpy as np

def generate_data(rows):

    data = []

    payment_methods = ["credit_card", "debit_card", "paypal", "crypto"]
    categories = ["electronics", "clothing", "books", "home", "sports"]
    devices = ["mobile", "desktop", "tablet"]
    browsers = ["chrome", "firefox", "safari", "edge"]
    membership = ["bronze", "silver", "gold", "platinum"]

    for i in range(rows):

        price = np.random.lognormal(mean=3, sigma=0.5)
        quantity = np.random.poisson(2) + 1
        discount = np.random.beta(2,5)
        tax = price * 0.19

        total = (price * quantity) * (1-discount) + tax

        age = int(np.random.normal(35,10))

        row = {
            "transaction_id": i,
            "user_id": random.randint(1000,5000),
            "product_id": random.randint(1,1000),
            "category": random.choice(categories),
            "product_price": round(price,2),
            "quantity": quantity,
            "discount": round(discount,2),
            "tax": round(tax,2),
            "total_amount": round(total,2),
            "payment_method": random.choice(payment_methods),
            "country": "Colombia",
            "city": random.choice(["Bogota","Medellin","Cali"]),
            "device_type": random.choice(devices),
            "browser": random.choice(browsers),
            "purchase_hour": random.randint(0,23),
            "purchase_day": random.randint(1,28),
            "purchase_month": random.randint(1,12),
            "shipping_cost": round(np.random.gamma(2,3),2),
            "delivery_days": random.randint(1,7),
            "returned": random.choice([0,1]),
            "rating": random.randint(1,5),
            "loyalty_points": random.randint(0,500),
            "user_age": age,
            "user_gender": random.choice(["M","F"]),
            "membership_level": random.choice(membership),
            "session_time": np.random.exponential(10),
            "cart_items": random.randint(1,10),
            "stock_before": random.randint(50,500),
            "stock_after": random.randint(0,50),
            "fraud_score": round(np.random.beta(2,8),2)
        }

        data.append(row)

    return pd.DataFrame(data)


df = generate_data(1000)
df.to_csv("synthetic_ecommerce_data.csv", index=False)

print(df.head())
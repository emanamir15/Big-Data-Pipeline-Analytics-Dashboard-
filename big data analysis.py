import pandas as pd

print("=" * 70)
print("OLIST BRAZILIAN E-COMMERCE DATA ANALYSIS PROJECT")
print("=" * 70)


# LOAD DATASETS

customers = pd.read_csv(f"{DATA_FOLDER}/olist_customers_dataset.csv")
orders = pd.read_csv(f"{DATA_FOLDER}/olist_orders_dataset.csv")
payments = pd.read_csv(f"{DATA_FOLDER}/olist_order_payments_dataset.csv")
reviews = pd.read_csv(f"{DATA_FOLDER}/olist_order_reviews_dataset.csv")
products = pd.read_csv(f"{DATA_FOLDER}/olist_products_dataset.csv")
sellers = pd.read_csv(f"{DATA_FOLDER}/olist_sellers_dataset.csv")
order_items = pd.read_csv(f"{DATA_FOLDER}/olist_order_items_dataset.csv")

print("\n✔ ALL DATASETS LOADED SUCCESSFULLY")

# DATASET INFORMATION

datasets = {
    "Customers": customers,
    "Orders": orders,
    "Payments": payments,
    "Reviews": reviews,
    "Products": products,
    "Sellers": sellers,
    "Order Items": order_items
}

print("\n================ DATASET INFORMATION ================\n")

for name, df in datasets.items():
    print(f"{name}")
    print(f"Rows    : {df.shape[0]}")
    print(f"Columns : {df.shape[1]}")
    print("-" * 40)

# DATA CLEANING CHECK

print("\n================ DATA CLEANING ================\n")

for name, df in datasets.items():
    print(f"{name}")
    print("Missing Values :", df.isnull().sum().sum())
    print("Duplicates     :", df.duplicated().sum())
    print("-" * 40)

# CONVERT DATES

orders["order_purchase_timestamp"] = pd.to_datetime(
    orders["order_purchase_timestamp"]
)

orders["year"] = orders["order_purchase_timestamp"].dt.year
orders["month"] = orders["order_purchase_timestamp"].dt.to_period("M")

# BUSINESS KPIs

print("\n================ BUSINESS ANALYSIS ================\n")

total_orders = len(orders)
total_revenue = payments["payment_value"].sum()
avg_review = reviews["review_score"].mean()
avg_freight = order_items["freight_value"].mean()

cancelled_orders = len(
    orders[orders["order_status"] == "canceled"]
)

cancel_rate = (cancelled_orders / total_orders) * 100

print("Total Orders           :", total_orders)
print("Total Revenue          :", round(total_revenue, 2))
print("Average Review Score   :", round(avg_review, 2))
print("Average Freight Cost   :", round(avg_freight, 2))
print("Cancellation Rate (%)  :", round(cancel_rate, 2))

# PAYMENT ANALYSIS

print("\n================ PAYMENT ANALYSIS ================\n")

payment_methods = payments["payment_type"].value_counts()

print("Payment Methods Usage:")
print(payment_methods)

payment_revenue = (
    payments.groupby("payment_type")["payment_value"]
    .sum()
    .sort_values(ascending=False)
)

print("\nRevenue by Payment Type:")
print(payment_revenue)

# ORDER STATUS ANALYSIS

print("\n================ ORDER STATUS ANALYSIS ================\n")

status_counts = orders["order_status"].value_counts()

print(status_counts)

print("\nOrder Status Percentage:")

status_percent = (
    status_counts / len(orders) * 100
).round(2)

print(status_percent)

# CUSTOMER ANALYSIS

print("\n================ CUSTOMER ANALYSIS ================\n")

top_states = customers["customer_state"].value_counts().head(10)

print("Top 10 Customer States:")
print(top_states)

avg_orders_per_customer = len(orders) / len(customers)

print("\nAverage Orders Per Customer:")
print(round(avg_orders_per_customer, 2))

# PRODUCT ANALYSIS

print("\n================ PRODUCT ANALYSIS ================\n")

top_categories = (
    products["product_category_name"]
    .value_counts()
    .head(10)
)

print("Top Product Categories:")
print(top_categories)

print("\nCategory Share (%):")
print(
    (
        top_categories / len(products) * 100
    ).round(2)
)

# YEARLY ORDERS

print("\n================ YEARLY ORDERS ================\n")

yearly_orders = (
    orders["year"]
    .value_counts()
    .sort_index()
)

print(yearly_orders)

# MONTHLY ORDERS

print("\n================ MONTHLY ORDERS ================\n")

monthly_orders = (
    orders.groupby("month")
    .size()
    .reset_index(name="orders")
)

print(monthly_orders.head())

# MONTHLY REVENUE

order_payment = orders.merge(
    payments,
    on="order_id",
    how="inner"
)

monthly_revenue = (
    order_payment
    .groupby("month")["payment_value"]
    .sum()
    .reset_index()
)

print("\n================ MONTHLY REVENUE ================\n")

print(monthly_revenue.head())

# REVIEW DISTRIBUTION

print("\n================ REVIEW ANALYSIS ================\n")

review_distribution = (
    reviews["review_score"]
    .value_counts()
    .sort_index()
)

print(review_distribution)

# SELLER PERFORMANCE

seller_revenue = (
    order_items
    .merge(payments, on="order_id")
    .groupby("seller_id")["payment_value"]
    .sum()
    .reset_index()
    .sort_values(
        by="payment_value",
        ascending=False
    )
)

print("\nTop 10 Sellers by Revenue:\n")
print(seller_revenue.head(10))

# EXPORT FILES FOR LOOKER STUDIO

print("\n================ EXPORTING FILES ================\n")

# KPI Summary

summary = pd.DataFrame({
    "Metric": [
        "Total Orders",
        "Total Revenue",
        "Average Review Score",
        "Average Freight Cost",
        "Cancellation Rate (%)"
    ],
    "Value": [
        total_orders,
        total_revenue,
        avg_review,
        avg_freight,
        cancel_rate
    ]
})

summary.to_csv("kpi_summary.csv", index=False)

# Monthly Revenue

monthly_revenue.to_csv(
    "monthly_revenue.csv",
    index=False
)

# Monthly Orders

monthly_orders.to_csv(
    "monthly_orders.csv",
    index=False
)

# Order Status

status_counts.reset_index().rename(
    columns={
        "index": "order_status",
        "order_status": "count"
    }
).to_csv(
    "order_status.csv",
    index=False
)

# Payment Methods

payment_revenue.reset_index().to_csv(
    "payment_methods.csv",
    index=False
)

# Customer States

customers["customer_state"] \
    .value_counts() \
    .reset_index() \
    .rename(
        columns={
            "index": "state",
            "customer_state": "customers"
        }
    ) \
    .to_csv(
        "customer_states.csv",
        index=False
    )

# Product Categories

products["product_category_name"] \
    .value_counts() \
    .reset_index() \
    .rename(
        columns={
            "index": "category",
            "product_category_name": "count"
        }
    ) \
    .to_csv(
        "product_categories.csv",
        index=False
    )

# Review Distribution

review_distribution.reset_index() \
    .rename(
        columns={
            "index": "review_score",
            "review_score": "count"
        }
    ) \
    .to_csv(
        "review_distribution.csv",
        index=False
    )

# Seller Revenue

seller_revenue.to_csv(
    "seller_revenue.csv",
    index=False
)

print("\n================ FINAL SUMMARY ================\n")
print(summary)

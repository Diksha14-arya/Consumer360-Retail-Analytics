import pandas as pd

# Load dataset
df = pd.read_csv("online_retail.csv")

# Data Cleaning
df = df.dropna()
df = df.drop_duplicates()

# Create Total Price
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

# Convert date
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Today's date
today = df["InvoiceDate"].max()

# RFM Calculation
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (today - x.max()).days,
    "InvoiceNo": "count",
    "TotalPrice": "sum"
})

# Rename columns
rfm.columns = ["Recency", "Frequency", "Monetary"]

# RFM Scores
rfm["R"] = pd.qcut(rfm["Recency"], 5, labels=[5,4,3,2,1])
rfm["F"] = pd.qcut(rfm["Frequency"].rank(method='first'), 5, labels=[1,2,3,4,5])
rfm["M"] = pd.qcut(rfm["Monetary"], 5, labels=[1,2,3,4,5])

# Customer Segmentation
def segment(row):
    if row["R"] == 5 and row["F"] == 5:
        return "Champion"
    elif row["R"] >= 4:
        return "Loyal"
    elif row["R"] <= 2:
        return "At Risk"
    else:
        return "Regular"

rfm["Segment"] = rfm.apply(segment, axis=1)

# Save output
rfm.to_csv("rfm_output.csv")

print("Project Completed Successfully")
print(rfm.head())
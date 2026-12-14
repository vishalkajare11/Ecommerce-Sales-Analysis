import pandas as pd

# 1. Data load
df = pd.read_csv("Capstone.csv")  #file name
df["OrderDate"] = pd.to_datetime(df["OrderDate"])

# # 2. New columns
df["DiscountAmount"] = df["Revenue"] * df["DiscountPct"] / 100
df["NetRevenue"] = df["Revenue"] - df["DiscountAmount"]
df["NetProfit"] = df["Profit"] - df["DiscountAmount"]
df.to_csv("sales_clean.csv", index=False)

# # 3. Data check
print("Missing:", df.isna().sum().sum())
print("Duplicate OrderID:", df["OrderID"].duplicated().sum())

# # 4. Question 1
d = df[df["OrderStatus"] == "Delivered"]
y = d.groupby(d["OrderDate"].dt.year).agg(
    orders=("OrderID", "count"),
    revenue=("NetRevenue", "sum"),
    profit=("NetProfit", "sum"))

pd.options.display.float_format = "{:,.2f}".format
print(y)
print(y.pct_change() * 100)

m = d.groupby([d["OrderDate"].dt.month, d["OrderDate"].dt.year])["NetRevenue"].sum().unstack()
m["Average"] = m.mean(axis=1)
print(m)

days = d.groupby(d["OrderDate"].dt.month)["OrderDate"].nunique()
print("Per day revenue:")
print(d.groupby(d["OrderDate"].dt.month)["NetRevenue"].sum() / days)

# Q3: Revenue lost to returns and cancellations
s = df.groupby("OrderStatus").agg(
    orders=("OrderID", "count"),
    revenue=("NetRevenue", "sum"),
    profit=("NetProfit", "sum"))
s["revenue_share_%"] = s["revenue"] / s["revenue"].sum() * 100
print("\n--- Q3 ---")
print(s)

lost = df[df["OrderStatus"] != "Delivered"]
print(lost.groupby([lost["OrderDate"].dt.year, "OrderStatus"])["NetRevenue"].sum().unstack())


#Q4: Return and cancel rate by dimension
print("\n--- Q4 ---")
overall = df["OrderStatus"].value_counts(normalize=True) * 100
print(overall)

for col in ["Category", "Product", "Brand", "Country", "PaymentMethod", "CustomerSegment"]:
    t = pd.crosstab(df[col], df["OrderStatus"], normalize="index") * 100
    t["Lost_%"] = t["Returned"] + t["Cancelled"]
    t["orders"] = df[col].value_counts()
    print("\n", t.sort_values("Lost_%", ascending=False))
    
    # Q5: Impact of discount
print("\n--- Q5 ---")
q = d.groupby("DiscountPct").agg(
    orders=("OrderID", "count"),
    avg_qty=("Quantity", "mean"),
    revenue=("NetRevenue", "sum"),
    profit=("NetProfit", "sum"),
    discount_given=("DiscountAmount", "sum"))
q["margin_%"] = q["profit"] / q["revenue"] * 100
q["profit_per_order"] = q["profit"] / q["orders"]
print(q)


# Q6: Pareto of profit by product
print("\n--- Q6 ---")
p = d.groupby("Product").agg(
    revenue=("NetRevenue", "sum"),
    profit=("NetProfit", "sum")).sort_values("profit", ascending=False)
p["margin_%"] = p["profit"] / p["revenue"] * 100
p["profit_share_%"] = p["profit"] / p["profit"].sum() * 100
p["cum_share_%"] = p["profit_share_%"].cumsum()
print(p)


# Q8: Repeat vs one-time customers
print("\n--- Q8 ---")
c = d.groupby("CustomerID").agg(
    orders=("OrderID", "count"),
    revenue=("NetRevenue", "sum"),
    profit=("NetProfit", "sum"))
print(c["orders"].describe())
print("Customers with 1 order:", (c["orders"] == 1).sum(), "of", len(c))

c["type"] = c["orders"].apply(lambda x: "Repeat" if x > 1 else "One-time")
r = c.groupby("type").agg(customers=("revenue", "count"), revenue=("revenue", "sum"), profit=("profit", "sum"))
r["revenue_share_%"] = r["revenue"] / r["revenue"].sum() * 100
print(r)

top = c.sort_values("revenue", ascending=False)
print("Top 10% customers revenue share:", top.head(len(top) // 10)["revenue"].sum() / top["revenue"].sum() * 100)


# Q9: RFM segmentation
print("\n--- Q9 ---")
snap = d["OrderDate"].max() + pd.Timedelta(days=1)
rfm = d.groupby("CustomerID").agg(
    recency=("OrderDate", lambda x: (snap - x.max()).days),
    frequency=("OrderID", "count"),
    monetary=("NetRevenue", "sum"))

rfm["R"] = pd.qcut(rfm["recency"], 4, labels=[4, 3, 2, 1]).astype(int)
rfm["F"] = pd.qcut(rfm["frequency"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)
rfm["M"] = pd.qcut(rfm["monetary"].rank(method="first"), 4, labels=[1, 2, 3, 4]).astype(int)

def seg(r):
    if r["R"] >= 3 and r["F"] >= 3: return "Champions"
    if r["R"] <= 2 and r["F"] >= 3: return "At Risk"
    if r["R"] >= 3 and r["F"] <= 2: return "Recent / Low frequency"
    return "Lost / Low value"

rfm["segment"] = rfm.apply(seg, axis=1)
out = rfm.groupby("segment").agg(
    customers=("monetary", "count"),
    avg_recency_days=("recency", "mean"),
    avg_orders=("frequency", "mean"),
    revenue=("monetary", "sum"))
out["revenue_share_%"] = out["revenue"] / out["revenue"].sum() * 100
print(out)
print(rfm["recency"].describe())



rfm.reset_index().to_csv("rfm_segments.csv", index=False)


# Q10: AOV and margin by segment and country
print("\n--- Q10 ---")
for col in ["CustomerSegment", "Country", "Category"]:
    t = d.groupby(col).agg(
        orders=("OrderID", "count"),
        revenue=("NetRevenue", "sum"),
        profit=("NetProfit", "sum"))
    t["AOV"] = t["revenue"] / t["orders"]
    t["margin_%"] = t["profit"] / t["revenue"] * 100
    print("\n", t.sort_values("AOV", ascending=False))
    
    


import numpy as np
from scipy.stats import spearmanr

g = df.groupby("DiscountPct").agg(
    orders=("OrderID", "count"),
    returned=("OrderStatus", lambda s: (s == "Returned").sum()))
g["return_%"] = g["returned"] / g["orders"] * 100
g["+-_margin"] = 1.96 * np.sqrt(g["return_%"] / 100 * (1 - g["return_%"] / 100) / g["orders"]) * 100
print(g.round(2))

r = (df["OrderStatus"] == "Returned").astype(int)
print(spearmanr(df["DiscountPct"], r))




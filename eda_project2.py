# ============================================================
# DECODELABS DATA ANALYTICS PROJECT 2
# EXPLORATORY DATA ANALYSIS (EDA)
# ============================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ============================================================
# 1. CREATE OUTPUT FOLDERS
# ============================================================

os.makedirs("charts", exist_ok=True)
os.makedirs("output", exist_ok=True)

print("=" * 60)
print("DECODELABS PROJECT 2 - EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ============================================================
# 2. LOAD DATASET
# ============================================================

file_name = "Dataset for Data Analytics.xlsx"

df = pd.read_excel(file_name)

print("\nDATASET LOADED SUCCESSFULLY")

print("\nDataset Shape:")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# ============================================================
# 3. INITIAL DATA INSPECTION
# ============================================================

print("\n" + "=" * 60)
print("FIRST 5 ROWS")
print("=" * 60)

print(df.head())

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nDATA TYPES AND INFORMATION:")
print(df.info())

# ============================================================
# 4. CONVERT DATE COLUMN
# ============================================================

df["Date"] = pd.to_datetime(df["Date"])

print("\nDATE COLUMN CONVERTED SUCCESSFULLY")

print("Date Range:")
print("Start Date:", df["Date"].min())
print("End Date:", df["Date"].max())

# ============================================================
# 5. MISSING VALUE ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("MISSING VALUE ANALYSIS")
print("=" * 60)

missing_count = df.isnull().sum()

missing_percentage = (
    df.isnull().sum() / len(df) * 100
).round(2)

missing_table = pd.DataFrame({
    "Missing Count": missing_count,
    "Missing Percentage": missing_percentage
})

print(missing_table)

# ============================================================
# 6. DUPLICATE ANALYSIS
# ============================================================

print("\n" + "=" * 60)
print("DUPLICATE ANALYSIS")
print("=" * 60)

duplicate_rows = df.duplicated().sum()

duplicate_orderid = df["OrderID"].duplicated().sum()

duplicate_tracking = df["TrackingNumber"].duplicated().sum()

duplicate_table = pd.DataFrame({
    "Check": [
        "Duplicate Rows",
        "Duplicate OrderID",
        "Duplicate TrackingNumber"
    ],
    "Count": [
        duplicate_rows,
        duplicate_orderid,
        duplicate_tracking
    ]
})

print(duplicate_table)

# ============================================================
# 7. VALIDATE TOTAL PRICE
# ============================================================

print("\n" + "=" * 60)
print("TOTAL PRICE VALIDATION")
print("=" * 60)

df["CalculatedTotal"] = (
    df["Quantity"] * df["UnitPrice"]
).round(2)

df["Difference"] = (
    df["TotalPrice"] - df["CalculatedTotal"]
).round(2)

mismatches = (
    df["Difference"].abs() > 0.01
).sum()

print("Number of TotalPrice mismatches:", mismatches)

# ============================================================
# 8. BASIC DESCRIPTIVE STATISTICS
# ============================================================

print("\n" + "=" * 60)
print("BASIC DESCRIPTIVE STATISTICS")
print("=" * 60)

numeric_columns = [
    "Quantity",
    "UnitPrice",
    "ItemsInCart",
    "TotalPrice"
]

statistics = df[numeric_columns].agg([
    "count",
    "mean",
    "median",
    "std",
    "min",
    "max"
]).T

statistics = statistics.round(2)

print(statistics)

# ============================================================
# 9. CHART 1 - TOTAL PRICE DISTRIBUTION
# ============================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="TotalPrice",
    bins=30,
    kde=True
)

plt.title("Distribution of Total Price")
plt.xlabel("Total Price")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    "charts/01_totalprice_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 10. CHART 2 - QUANTITY DISTRIBUTION
# ============================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="Quantity",
    bins=10,
    kde=True
)

plt.title("Distribution of Quantity")
plt.xlabel("Quantity")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    "charts/02_quantity_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 11. CHART 3 - UNIT PRICE DISTRIBUTION
# ============================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="UnitPrice",
    bins=30,
    kde=True
)

plt.title("Distribution of Unit Price")
plt.xlabel("Unit Price")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    "charts/03_unitprice_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 12. CHART 4 - ITEMS IN CART DISTRIBUTION
# ============================================================

plt.figure(figsize=(10, 6))

sns.histplot(
    data=df,
    x="ItemsInCart",
    bins=15,
    kde=True
)

plt.title("Distribution of Items in Cart")
plt.xlabel("Items in Cart")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig(
    "charts/04_itemsincart_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 13. CHART 5 - TOTAL PRICE BOXPLOT
# ============================================================

plt.figure(figsize=(10, 5))

sns.boxplot(
    x=df["TotalPrice"]
)

plt.title("Boxplot of Total Price")
plt.xlabel("Total Price")

plt.tight_layout()

plt.savefig(
    "charts/05_totalprice_boxplot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 14. CHART 6 - QUANTITY BOXPLOT
# ============================================================

plt.figure(figsize=(10, 5))

sns.boxplot(
    x=df["Quantity"]
)

plt.title("Boxplot of Quantity")
plt.xlabel("Quantity")

plt.tight_layout()

plt.savefig(
    "charts/06_quantity_boxplot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 15. OUTLIER DETECTION USING IQR
# ============================================================

print("\n" + "=" * 60)
print("OUTLIER ANALYSIS - IQR METHOD")
print("=" * 60)

Q1 = df["TotalPrice"].quantile(0.25)

Q3 = df["TotalPrice"].quantile(0.75)

IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR

upper_bound = Q3 + 1.5 * IQR

outliers = df[
    (df["TotalPrice"] < lower_bound) |
    (df["TotalPrice"] > upper_bound)
]

print("Q1:", round(Q1, 2))
print("Q3:", round(Q3, 2))
print("IQR:", round(IQR, 2))
print("Lower Bound:", round(lower_bound, 2))
print("Upper Bound:", round(upper_bound, 2))

print("\nNumber of Outliers:", len(outliers))

print("\nOutlier Records:")

print(
    outliers[
        [
            "OrderID",
            "Product",
            "Quantity",
            "UnitPrice",
            "TotalPrice"
        ]
    ]
)

# ============================================================
# 16. MONTHLY REVENUE ANALYSIS
# ============================================================

df["Month"] = (
    df["Date"]
    .dt
    .to_period("M")
    .astype(str)
)

monthly_revenue = df.groupby("Month").agg(

    Orders=("OrderID", "count"),

    Revenue=("TotalPrice", "sum"),

    Average_Order_Value=("TotalPrice", "mean")

).reset_index()

monthly_revenue = monthly_revenue.round(2)

print("\n" + "=" * 60)
print("MONTHLY REVENUE ANALYSIS")
print("=" * 60)

print(monthly_revenue)

# ============================================================
# 17. CHART 7 - MONTHLY REVENUE TREND
# ============================================================

plt.figure(figsize=(14, 6))

plt.plot(
    monthly_revenue["Month"],
    monthly_revenue["Revenue"],
    marker="o"
)

plt.title("Monthly Revenue Trend")

plt.xlabel("Month")

plt.ylabel("Revenue")

plt.xticks(rotation=75)

plt.tight_layout()

plt.savefig(
    "charts/07_monthly_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 18. PRODUCT ANALYSIS
# ============================================================

product_analysis = df.groupby("Product").agg(

    Orders=("OrderID", "count"),

    Quantity=("Quantity", "sum"),

    Revenue=("TotalPrice", "sum"),

    Average_Order_Value=("TotalPrice", "mean")

).reset_index()

product_analysis = product_analysis.sort_values(
    "Revenue",
    ascending=False
)

product_analysis = product_analysis.round(2)

print("\n" + "=" * 60)
print("PRODUCT ANALYSIS")
print("=" * 60)

print(product_analysis)

# ============================================================
# 19. CHART 8 - PRODUCT REVENUE
# ============================================================

plt.figure(figsize=(10, 6))

sns.barplot(
    data=product_analysis,
    x="Product",
    y="Revenue"
)

plt.title("Revenue by Product")

plt.xlabel("Product")

plt.ylabel("Revenue")

plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    "charts/08_product_revenue.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 20. ORDER STATUS ANALYSIS
# ============================================================

status_analysis = df.groupby("OrderStatus").agg(

    Orders=("OrderID", "count"),

    Revenue=("TotalPrice", "sum"),

    Average_Order_Value=("TotalPrice", "mean")

).reset_index()

status_analysis["Order_Share_Percent"] = (

    status_analysis["Orders"] / len(df) * 100

)

status_analysis = status_analysis.sort_values(
    "Orders",
    ascending=False
)

status_analysis = status_analysis.round(2)

print("\n" + "=" * 60)
print("ORDER STATUS ANALYSIS")
print("=" * 60)

print(status_analysis)

# ============================================================
# 21. CHART 9 - ORDER STATUS
# ============================================================

plt.figure(figsize=(10, 6))

sns.barplot(
    data=status_analysis,
    x="OrderStatus",
    y="Orders"
)

plt.title("Orders by Order Status")

plt.xlabel("Order Status")

plt.ylabel("Number of Orders")

plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    "charts/09_order_status.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 22. PAYMENT METHOD ANALYSIS
# ============================================================

payment_analysis = df.groupby("PaymentMethod").agg(

    Orders=("OrderID", "count"),

    Revenue=("TotalPrice", "sum"),

    Average_Order_Value=("TotalPrice", "mean")

).reset_index()

payment_analysis = payment_analysis.sort_values(
    "Revenue",
    ascending=False
)

payment_analysis = payment_analysis.round(2)

print("\n" + "=" * 60)
print("PAYMENT METHOD ANALYSIS")
print("=" * 60)

print(payment_analysis)

# ============================================================
# 23. CHART 10 - PAYMENT METHOD
# ============================================================

plt.figure(figsize=(10, 6))

sns.barplot(
    data=payment_analysis,
    x="PaymentMethod",
    y="Orders"
)

plt.title("Orders by Payment Method")

plt.xlabel("Payment Method")

plt.ylabel("Number of Orders")

plt.xticks(rotation=20)

plt.tight_layout()

plt.savefig(
    "charts/10_payment_method.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 24. REFERRAL SOURCE ANALYSIS
# ============================================================

referral_analysis = df.groupby("ReferralSource").agg(

    Orders=("OrderID", "count"),

    Revenue=("TotalPrice", "sum"),

    Average_Order_Value=("TotalPrice", "mean")

).reset_index()

referral_analysis = referral_analysis.sort_values(
    "Revenue",
    ascending=False
)

referral_analysis = referral_analysis.round(2)

print("\n" + "=" * 60)
print("REFERRAL SOURCE ANALYSIS")
print("=" * 60)

print(referral_analysis)

# ============================================================
# 25. CHART 11 - REFERRAL SOURCE
# ============================================================

plt.figure(figsize=(10, 6))

sns.barplot(
    data=referral_analysis,
    x="ReferralSource",
    y="Orders"
)

plt.title("Orders by Referral Source")

plt.xlabel("Referral Source")

plt.ylabel("Number of Orders")

plt.xticks(rotation=25)

plt.tight_layout()

plt.savefig(
    "charts/11_referral_source.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 26. CORRELATION ANALYSIS
# ============================================================

correlation = df[
    [
        "Quantity",
        "UnitPrice",
        "ItemsInCart",
        "TotalPrice"
    ]
].corr()

correlation = correlation.round(3)

print("\n" + "=" * 60)
print("CORRELATION ANALYSIS")
print("=" * 60)

print(correlation)

# ============================================================
# 27. CHART 12 - CORRELATION HEATMAP
# ============================================================

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig(
    "charts/12_correlation_heatmap.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ============================================================
# 28. CANCELLED + RETURNED ANALYSIS
# ============================================================

cancelled_returned = df[
    df["OrderStatus"].isin(
        ["Cancelled", "Returned"]
    )
]

cancelled_returned_count = len(cancelled_returned)

cancelled_returned_percentage = round(
    cancelled_returned_count / len(df) * 100,
    2
)

print("\n" + "=" * 60)
print("CANCELLED + RETURNED ANALYSIS")
print("=" * 60)

print(
    "Cancelled + Returned Orders:",
    cancelled_returned_count
)

print(
    "Percentage:",
    cancelled_returned_percentage,
    "%"
)

# ============================================================
# 29. KEY RESULTS
# ============================================================

top_product = product_analysis.iloc[0]

top_payment = payment_analysis.iloc[0]

top_referral = referral_analysis.iloc[0]

highest_month = monthly_revenue.loc[
    monthly_revenue["Revenue"].idxmax()
]

print("\n" + "=" * 60)
print("KEY PROJECT FINDINGS")
print("=" * 60)

print("\nTotal Orders:", len(df))

print(
    "\nHighest Revenue Product:",
    top_product["Product"]
)

print(
    "Product Revenue:",
    top_product["Revenue"]
)

print(
    "\nHighest Revenue Payment Method:",
    top_payment["PaymentMethod"]
)

print(
    "Payment Method Revenue:",
    top_payment["Revenue"]
)

print(
    "\nTop Referral Source:",
    top_referral["ReferralSource"]
)

print(
    "Referral Revenue:",
    top_referral["Revenue"]
)

print(
    "\nHighest Revenue Month:",
    highest_month["Month"]
)

print(
    "Monthly Revenue:",
    highest_month["Revenue"]
)

print(
    "\nCancelled + Returned Percentage:",
    cancelled_returned_percentage,
    "%"
)

print(
    "\nNumber of TotalPrice Outliers:",
    len(outliers)
)

# ============================================================
# 30. SAVE RESULTS TO EXCEL
# ============================================================

print("\n" + "=" * 60)
print("SAVING ANALYSIS RESULTS")
print("=" * 60)

# Remove helper columns for clean dataset export

cleaned_data = df.drop(
    columns=[
        "CalculatedTotal",
        "Difference",
        "Month"
    ]
)

output_file = "output/EDA_Analysis_Results.xlsx"

with pd.ExcelWriter(
    output_file,
    engine="openpyxl"
) as writer:

    cleaned_data.to_excel(
        writer,
        sheet_name="Cleaned_Data",
        index=False
    )

    missing_table.to_excel(
        writer,
        sheet_name="Missing_Values"
    )

    duplicate_table.to_excel(
        writer,
        sheet_name="Duplicate_Check",
        index=False
    )

    statistics.to_excel(
        writer,
        sheet_name="Basic_Statistics"
    )

    outliers.to_excel(
        writer,
        sheet_name="Outliers",
        index=False
    )

    monthly_revenue.to_excel(
        writer,
        sheet_name="Monthly_Revenue",
        index=False
    )

    product_analysis.to_excel(
        writer,
        sheet_name="Product_Analysis",
        index=False
    )

    status_analysis.to_excel(
        writer,
        sheet_name="Status_Analysis",
        index=False
    )

    payment_analysis.to_excel(
        writer,
        sheet_name="Payment_Analysis",
        index=False
    )

    referral_analysis.to_excel(
        writer,
        sheet_name="Referral_Analysis",
        index=False
    )

    correlation.to_excel(
        writer,
        sheet_name="Correlation"
    )

print(
    "Excel file saved successfully:"
)

print(output_file)

# ============================================================
# 31. SAVE SUMMARY AS TEXT FILE
# ============================================================

summary_file = "output/Project_Summary.txt"

with open(
    summary_file,
    "w",
    encoding="utf-8"
) as file:

    file.write(
        "DECODELABS PROJECT 2 - EXPLORATORY DATA ANALYSIS\n"
    )

    file.write(
        "=" * 60 + "\n\n"
    )

    file.write(
        f"Total Records: {len(df)}\n"
    )

    file.write(
        f"Total Columns: {len(df.columns)}\n"
    )

    file.write(
        f"Duplicate Rows: {duplicate_rows}\n"
    )

    file.write(
        f"Missing CouponCode Values: "
        f"{df['CouponCode'].isnull().sum()}\n"
    )

    file.write(
        f"TotalPrice Outliers: {len(outliers)}\n"
    )

    file.write(
        f"Cancelled + Returned Orders: "
        f"{cancelled_returned_count}\n"
    )

    file.write(
        f"Cancelled + Returned Percentage: "
        f"{cancelled_returned_percentage}%\n"
    )

    file.write(
        f"Top Revenue Product: "
        f"{top_product['Product']}\n"
    )

    file.write(
        f"Top Product Revenue: "
        f"{top_product['Revenue']}\n"
    )

    file.write(
        f"Top Payment Method: "
        f"{top_payment['PaymentMethod']}\n"
    )

    file.write(
        f"Top Referral Source: "
        f"{top_referral['ReferralSource']}\n"
    )

    file.write(
        f"Highest Revenue Month: "
        f"{highest_month['Month']}\n"
    )

print(
    "Summary file saved successfully:"
)

print(summary_file)

# ============================================================
# 32. PROJECT COMPLETION MESSAGE
# ============================================================

print("\n" + "=" * 60)

print("PROJECT COMPLETED SUCCESSFULLY!")

print("=" * 60)

print("\nGenerated Files:")

print("\n1. charts/")
print("   - 12 EDA charts")

print("\n2. output/EDA_Analysis_Results.xlsx")
print("   - Complete analysis tables")

print("\n3. output/Project_Summary.txt")
print("   - Final project findings")

print("\nYour DecodeLabs Project 2 EDA is ready!")
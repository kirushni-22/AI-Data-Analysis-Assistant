import pandas as pd

from analysis import (
    total_sales,
    average_sales,
    best_selling_product,
    monthly_sales,
    check_missing_values,
    remove_missing_values,
    fill_missing_values,
    check_duplicates,
    remove_duplicates
)

from visualization import (
    product_sales_chart,
    monthly_sales_chart
)

from ai_analysis import generate_ai_insight



# ==========================
# READ CSV FILE
# ==========================

data = pd.read_csv("data/sales.csv")


print("Original Dataset")
print(data)



# ==========================
# DATA CLEANING
# ==========================

print("\nMissing Values Before Cleaning")
print(check_missing_values(data))


print("\nDuplicate Rows Before Cleaning")
print(check_duplicates(data))


# Fill missing values

data = fill_missing_values(data)


# Remove duplicate rows

data = remove_duplicates(data)



print("\nDataset After Cleaning")
print(data)



# ==========================
# DATA ANALYSIS
# ==========================


total = total_sales(data)


average = average_sales(data)


best_product, best_sales = best_selling_product(data)


monthly_result = monthly_sales(data)



print("\n====================")
print("SALES ANALYSIS")
print("====================")


print("Total Sales:", total)


print("Average Sales:", average)



print("\nBest Selling Product")

print("Product:", best_product)

print("Sales:", best_sales)



print("\nMonthly Sales")

for month, sales in monthly_result.items():

    print(f"{month}: ₹{sales}")



# ==========================
# VISUALIZATION
# ==========================


product_sales_chart(data)


monthly_sales_chart(data)



# ==========================
# AI SUMMARY
# ==========================


summary = f"""

Sales Report


Total Sales:

₹{total}



Average Sales:

₹{average}



Best Product:

{best_product}



Best Product Sales:

₹{best_sales}



Monthly Sales:


{monthly_result}


"""


# ==========================
# GEMINI AI INSIGHT
# ==========================


ai_response = generate_ai_insight(summary)



print("\n====================")
print("AI BUSINESS INSIGHT")
print("====================")


print(ai_response)


from report_generator import generate_report
report = generate_report(
    total,
    average,
    best_product,
    best_sales,
    monthly_result,
    ai_response
)


print("\nReport Generated:")
print(report)
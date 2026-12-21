import matplotlib.pyplot as plt
import pandas as pd
import os


# Create charts folder if not exists
os.makedirs("charts", exist_ok=True)



def get_numeric_column(data):

    numeric_columns = data.select_dtypes(
        include="number"
    ).columns

    if len(numeric_columns) == 0:
        return None

    return numeric_columns[0]



def product_sales_chart(data):

    numeric_column = "Amount"

    if numeric_column not in data.columns:
        numeric_column = get_numeric_column(data)


    if numeric_column is None:
        return False


    # Select correct category column

    possible_columns = [
        "Category",
        "Sub-Category",
        "Product",
        "City"
    ]


    category_column = None


    for col in possible_columns:

        if col in data.columns:
            category_column = col
            break



    if category_column is None:
        return False



    sales = (
        data.groupby(category_column)[numeric_column]
        .sum()
        .sort_values(
            ascending=False
        )
    )


    plt.figure(figsize=(8,5))


    sales.plot(
        kind="bar"
    )


    plt.title(
        f"Sales By {category_column}"
    )


    plt.xlabel(
        category_column
    )


    plt.ylabel(
        numeric_column
    )


    plt.xticks(
        rotation=45
    )


    plt.tight_layout()


    plt.savefig(
        "charts/product_sales.png"
    )


    plt.close()


    return True




def monthly_sales_chart(data):

    if "Year-Month" not in data.columns:
        return False


    if "Amount" in data.columns:
        numeric_column = "Amount"

    else:
        numeric_column = get_numeric_column(data)



    monthly = (
        data.groupby("Year-Month")[numeric_column]
        .sum()
    )



    plt.figure(figsize=(8,5))


    monthly.plot(
        kind="line",
        marker="o"
    )


    plt.title(
        "Monthly Sales Trend"
    )


    plt.xlabel(
        "Month"
    )


    plt.ylabel(
        numeric_column
    )


    plt.xticks(
        rotation=45
    )


    plt.tight_layout()


    plt.savefig(
        "charts/monthly_sales.png"
    )


    plt.close()


    return True
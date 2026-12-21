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

    numeric_column = get_numeric_column(data)

    if numeric_column is None:
        return False


    text_columns = data.select_dtypes(
        include="object"
    ).columns


    if len(text_columns) == 0:
        return False


    product_column = text_columns[0]


    sales = (
        data.groupby(product_column)[numeric_column]
        .sum()
    )


    plt.figure(figsize=(6,4))

    sales.plot(kind="bar")


    plt.title("Sales By Product")

    plt.xlabel(product_column)

    plt.ylabel(numeric_column)


    plt.tight_layout()


    plt.savefig(
        "charts/product_sales.png"
    )


    plt.close()


    return True





def monthly_sales_chart(data):

    numeric_column = get_numeric_column(data)

    if numeric_column is None:
        return False



    # If Month column exists
    if "Month" in data.columns:

        sales = (
            data.groupby("Month")[numeric_column]
            .sum()
        )


    else:

        date_columns = data.select_dtypes(
            include="datetime"
        ).columns


        if len(date_columns) == 0:
            return False


        date_column = date_columns[0]


        data[date_column] = pd.to_datetime(
            data[date_column]
        )


        sales = (
            data.groupby(
                data[date_column].dt.month
            )[numeric_column]
            .sum()
        )



    plt.figure(figsize=(6,4))


    sales.plot(
        kind="line",
        marker="o"
    )


    plt.title("Monthly Sales Trend")

    plt.xlabel("Month")

    plt.ylabel(numeric_column)


    plt.tight_layout()


    plt.savefig(
        "charts/monthly_sales.png"
    )


    plt.close()


    return True
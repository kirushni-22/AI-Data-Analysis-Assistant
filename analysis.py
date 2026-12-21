import pandas as pd


# Find numeric column automatically
def get_numeric_column(data):

    numeric_columns = data.select_dtypes(
        include="number"
    ).columns

    if len(numeric_columns) == 0:
        return None

    return numeric_columns[0]


# Total sales
def total_sales(data):

    column = get_numeric_column(data)

    if column is None:
        return "No numeric column found"

    return data[column].sum()


# Average sales
def average_sales(data):

    column = get_numeric_column(data)

    if column is None:
        return "No numeric column found"

    return data[column].mean()


# Best selling product
def best_selling_product(data):

    numeric_column = get_numeric_column(data)

    if numeric_column is None:
        return "No numeric column found"

    text_columns = data.select_dtypes(
        include="object"
    ).columns

    if len(text_columns) == 0:
        return "No product column found"

    product_column = text_columns[0]

    product_sales = data.groupby(product_column)[numeric_column].sum()

    best_product = product_sales.idxmax()

    best_sales = product_sales.max()

    return best_product, best_sales


# Monthly sales
def monthly_sales(data):

    numeric_column = get_numeric_column(data)

    if numeric_column is None:
        return "No numeric column found"


    # Check date column
    date_columns = data.select_dtypes(
        include="datetime"
    ).columns


    if len(date_columns) > 0:

        date_column = date_columns[0]

        data[date_column] = pd.to_datetime(
            data[date_column]
        )

        monthly = (
            data.groupby(
                data[date_column].dt.month
            )[numeric_column]
            .sum()
        )

        return monthly


    # If Month column exists
    if "Month" in data.columns:

        return data.groupby("Month")[numeric_column].sum()


    return "No month/date column found"



# Missing values
def check_missing_values(data):
    return data.isnull().sum()



# Remove missing values
def remove_missing_values(data):

    cleaned_data = data.dropna()

    return cleaned_data



# Fill missing values
def fill_missing_values(data):

    filled_data = data.fillna(0)

    return filled_data



# Check duplicates
def check_duplicates(data):

    return data.duplicated().sum()



# Remove duplicates
def remove_duplicates(data):

    cleaned_data = data.drop_duplicates()

    return cleaned_data
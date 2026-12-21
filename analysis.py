def total_sales(data):
    total = data["Sales"].sum()
    return total


def average_sales(data):
    average = data["Sales"].mean()
    return average

def best_selling_product(data):
    product_sales = data.groupby("Product")["Sales"].sum()

    best_product = product_sales.idxmax()

    best_sales = product_sales.max()

    return best_product, best_sales


def monthly_sales(data):
    monthly = data.groupby("Month")["Sales"].sum()

    return monthly

def check_missing_values(data):
    return data.isnull().sum()

def remove_missing_values(data):
    cleaned_data = data.dropna()
    return cleaned_data

def fill_missing_values(data):
    filled_data = data.fillna(0)
    return filled_data

def check_duplicates(data):
    return data.duplicated().sum()

def remove_duplicates(data):
    cleaned_data = data.drop_duplicates()
    return cleaned_data
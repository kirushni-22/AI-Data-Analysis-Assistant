import matplotlib.pyplot as plt


def product_sales_chart(data):

    sales = data.groupby("Product")["Sales"].sum()

    plt.figure(figsize=(6,4))

    sales.plot(kind="bar")

    plt.title("Sales By Product")

    plt.xlabel("Product")

    plt.ylabel("Sales")

    plt.tight_layout()

    plt.savefig(
        "charts/product_sales.png"
    )

    plt.close()



def monthly_sales_chart(data):

    sales = data.groupby("Month")["Sales"].sum()


    plt.figure(figsize=(6,4))

    sales.plot(
        kind="line",
        marker="o"
    )


    plt.title("Monthly Sales Trend")

    plt.xlabel("Month")

    plt.ylabel("Sales")


    plt.tight_layout()


    plt.savefig(
        "charts/monthly_sales.png"
    )


    plt.close()
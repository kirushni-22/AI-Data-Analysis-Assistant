import streamlit as st
import pandas as pd
import sys

print(sys.executable)


from analysis import (
    total_sales,
    average_sales,
    best_selling_product,
    monthly_sales,
    fill_missing_values,
    remove_duplicates
)


from visualization import (
    product_sales_chart,
    monthly_sales_chart
)


from ai_analysis import generate_ai_insight


from report_generator import generate_report



# -----------------------
# PAGE CONFIG
# -----------------------

st.set_page_config(
    page_title="AI Data Analysis Assistant",
    layout="wide"
)



# -----------------------
# TITLE
# -----------------------

st.title("📊 AI Data Analysis Assistant")



st.write(
    "Upload your CSV file and get AI-powered business insights."
)



# -----------------------
# FILE UPLOAD
# -----------------------

uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)



if uploaded_file:


    # -----------------------
    # READ DATA
    # -----------------------

    data = pd.read_csv(uploaded_file)


    st.subheader("Dataset Columns")

    st.write(data.columns)


    st.subheader("Dataset Preview")

    st.dataframe(data)



    # -----------------------
    # DATA CLEANING
    # -----------------------

    data = fill_missing_values(data)

    data = remove_duplicates(data)



    st.subheader("Cleaned Dataset")

    st.dataframe(data)



    # -----------------------
    # ANALYSIS
    # -----------------------

    total = total_sales(data)

    average = average_sales(data)

    best_result = best_selling_product(data)


    if isinstance(best_result, tuple):

        best_product, best_sales = best_result

    else:

        best_product = "Not available"

        best_sales = 0



    monthly_result = monthly_sales(data)



    # -----------------------
    # METRICS
    # -----------------------

    col1, col2, col3 = st.columns(3)



    with col1:

        st.metric(
            "Total Sales",
            f"₹{total}"
        )



    with col2:

        st.metric(
            "Average Sales",
            f"₹{average}"
        )



    with col3:

        st.metric(
            "Best Product",
            best_product
        )



    # -----------------------
    # CHARTS
    # -----------------------

    st.subheader("📈 Sales Charts")



    if product_sales_chart(data):

        st.image(
            "charts/product_sales.png"
        )



    if monthly_sales_chart(data):

        st.image(
            "charts/monthly_sales.png"
        )



    # -----------------------
    # AI INSIGHT
    # -----------------------

    st.subheader("🤖 AI Business Insight")



    summary = f"""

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



    if st.button("Generate AI Business Insight"):


        with st.spinner(
            "AI is analyzing your data..."
        ):


            ai_response = generate_ai_insight(summary)



        st.write(ai_response)



        # -----------------------
        # PDF REPORT
        # -----------------------

        report = generate_report(
            total,
            average,
            best_product,
            best_sales,
            monthly_result,
            ai_response
        )



        with open(report, "rb") as file:


            st.download_button(

                label="📄 Download PDF Report",

                data=file,

                file_name=report,

                mime="application/pdf"

            )
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image
)

from reportlab.lib.styles import getSampleStyleSheet



def generate_report(
        total,
        average,
        best_product,
        best_sales,
        monthly_sales,
        ai_response
):


    file_name = "AI_Business_Report.pdf"


    doc = SimpleDocTemplate(
        file_name
    )


    styles = getSampleStyleSheet()


    content = []


    title = Paragraph(
        "AI Business Analysis Report",
        styles["Title"]
    )

    content.append(title)

    content.append(Spacer(1,20))



    content.append(
        Paragraph(
            f"""
            <b>Total Sales:</b> ₹{total}<br/>
            <b>Average Sales:</b> ₹{average}<br/>
            <b>Best Product:</b> {best_product}<br/>
            <b>Best Product Sales:</b> ₹{best_sales}
            """,
            styles["BodyText"]
        )
    )


    content.append(
        Spacer(1,20)
    )


    content.append(
        Paragraph(
            "Monthly Sales",
            styles["Heading2"]
        )
    )


    for month, sales in monthly_sales.items():

        content.append(
            Paragraph(
                f"{month}: ₹{sales}",
                styles["BodyText"]
            )
        )


    content.append(
        Spacer(1,20)
    )


    content.append(
        Paragraph(
            "AI Business Insights",
            styles["Heading2"]
        )
    )


    content.append(
        Paragraph(
            ai_response.replace("\n","<br/>"),
            styles["BodyText"]
        )
    )


    content.append(
        Spacer(1,20)
    )


    # Add charts

    content.append(
        Image(
            "charts/product_sales.png",
            width=300,
            height=200
        )
    )


    content.append(
        Image(
            "charts/monthly_sales.png",
            width=300,
            height=200
        )
    )


    doc.build(content)


    return file_name
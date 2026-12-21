import os
from dotenv import load_dotenv
from google import genai


import streamlit as st


client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)


def generate_ai_insight(data_summary):

    prompt = f"""

You are a business data analyst.

Analyze the following sales summary.

Important:
- Monthly sales trends are already available.
- Do not say monthly analysis is missing.
- Provide insights only from the given information.

Data:

{data_summary}

Give:
1. Sales Summary
2. Top Performing Product/Category
3. Problems
4. Recommendations

"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"AI service error: {e}"
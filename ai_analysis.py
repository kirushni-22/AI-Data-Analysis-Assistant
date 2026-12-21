import os
from dotenv import load_dotenv
from google import genai


import streamlit as st


client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)


def generate_ai_insight(data_summary):

    prompt = f"""
You are a business analyst.

Analyze this sales data:

{data_summary}

Provide the answer in this format:

## Sales Summary
(2-3 lines)

## Best Product
(Product name and reason)

## Problems
(List 3 problems)

## Recommendations
(List 5 actionable suggestions)

Keep the answer concise and professional.
"""


    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        return response.text

    except Exception as e:
        return f"AI service error: {e}"
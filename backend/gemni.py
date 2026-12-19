
import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from backend.database import run_query
from backend.sql_validator import validate_sql
import streamlit as st
#python -m streamlit run .\app\StoreApp.py
# Find project root
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load environment variables
load_dotenv(PROJECT_DIR / ".env")

# Get Gemini API key

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    try:
        API_KEY = st.secrets["GEMINI_API_KEY"]
    except Exception:
        raise ValueError("GEMINI_API_KEY not configured.")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is empty.")

# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


# Function to communicate with Gemini
def ask_gemini(prompt):

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt
    )

    return response.text
def classify_question(question):

    prompt = f"""
    You are a question classifier for a Superstore analytics chatbot.

    Classify the user's question into exactly one category:

    DATA:
    Questions requiring information or calculations from the
    Superstore dataset.

    GENERAL_BUSINESS:
    Questions about general business concepts, sales, profit,
    marketing, finance, or analytics.

    OUT_OF_SCOPE:
    Questions unrelated to Superstore analytics or general
    business knowledge.

    Return exactly one label:
    DATA, GENERAL_BUSINESS, or OUT_OF_SCOPE.

    USER QUESTION:
    {question}
    """

    classification = ask_gemini(prompt)

    return classification.strip().upper()
# Function to generate SQL
def generate_sql(question):

    schema = """
    Table name: superstore

    Columns:
    Row ID: BIGINT
    Order ID: VARCHAR
    Order Date: VARCHAR
    Ship Date: DATE
    Ship Mode: VARCHAR
    Customer ID: VARCHAR
    Customer Name: VARCHAR
    Segment: VARCHAR
    Country: VARCHAR
    City: VARCHAR
    State: VARCHAR
    Postal Code: VARCHAR
    Region: VARCHAR
    Product ID: VARCHAR
    Category: VARCHAR
    Sub-Category: VARCHAR
    Product Name: VARCHAR
    Sales: DOUBLE
    Quantity: BIGINT
    Discount: DOUBLE
    Profit: DOUBLE
    """

    prompt = f"""
    You are a professional SQL analyst.

    Convert the user's business question into DuckDB SQL.

    DATABASE SCHEMA:
    {schema}

    RULES:
    1. Generate SQL for the table superstore only.
    2. Generate SELECT queries only.
    3. Never generate INSERT, UPDATE, DELETE, DROP,
       ALTER, CREATE or other modification commands.
    4. Use double quotes around column names containing spaces.
    5. For total orders, use COUNT(DISTINCT "Order ID").
    6. Sales represents revenue.
    7. Profit represents business profit.
    8. Discount values are stored as percentages.
    9. Return SQL only, without Markdown or explanations.
    10. If the question cannot be answered from this schema,
        return OUT_OF_SCOPE.

    USER QUESTION:
    {question}
    """

    sql = ask_gemini(prompt)

    return sql.strip().replace("```sql", "").replace("```", "").strip()

def explain_result(question, sql, result):

    prompt = f"""
    You are a professional business data analyst.

    The user asked:
    {question}

    The SQL query executed:
    {sql}

    The actual database result:
    {result.to_string(index=False)}

    Explain the result in simple business language.

    Rules:
    1. Use only the actual database result.
    2. Do not invent numbers or make unsupported claims.
    3. Explain what the result means for the business.
    4. Keep the explanation clear and concise.
    """

    explanation = ask_gemini(prompt)

    return explanation

def general_business_response(question):

    prompt = f"""
    You are a professional business analyst.

    Answer the user's general business question clearly
    and simply.

    Do not invent Superstore dataset figures.
    If the user asks for a dataset-specific result,
    explain that the question requires dataset analysis.

    USER QUESTION:
    {question}
    """

    return ask_gemini(prompt)

def chatbot_response(question):

    # Step 1: Classify the question
    try:
        category = classify_question(question)
    except Exception:
        return "The AI service is temporarily unavailable. Please try again in a moment."

    # Step 2: Handle general business questions
    if category == "GENERAL_BUSINESS":
        return general_business_response(question)

    # Step 3: Handle unrelated questions
    if category == "OUT_OF_SCOPE":
        return "I can help with Superstore sales, profit, products, customers, and business analysis. Please ask a related question."

    # Step 4: Handle dataset questions
    if category == "DATA":

        # Generate SQL
        sql = generate_sql(question)

        if sql.upper() == "OUT_OF_SCOPE":
            return "Sorry, this question cannot be answered using the available Superstore dataset."

        # Validate SQL
        is_valid, message = validate_sql(sql)

        if not is_valid:
            return f"SQL validation failed: {message}"

        # Execute SQL
        try:
            result = run_query(sql)

            if result.empty:
                return "No results were found for your question."

            # Explain actual database results
            answer = explain_result(question, sql, result)

            return answer

        except Exception as e:
            return f"Unable to process your database question: {e}"

    return "I couldn't identify your question type. Please try rephrasing it."
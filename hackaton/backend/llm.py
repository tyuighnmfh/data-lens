import os
import json
from google import genai
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

# We expect GEMINI_API_KEY in the environment
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "your_api_key_here":
    client = None
    print("Warning: Gemini client could not be initialized. Using fallback mock.")
else:
    try:
        client = genai.Client(api_key=api_key)
    except Exception as e:
        client = None
        print(f"Warning: Gemini client could not be initialized. {e}")

class SQLResponse(BaseModel):
    sql: str
    can_answer: bool

def generate_sql_from_nl(query: str, schema: str) -> str:
    if not client:
        print("Warning: LLM Client not initialized. Using fallback mock for testing.")
        query_lower = query.lower()
        if "highest performing products" in query_lower or "top products" in query_lower:
            return "SELECT name, price FROM products ORDER BY price DESC LIMIT 5"
        elif "revenue trend" in query_lower or "over time" in query_lower:
            return "SELECT sale_date, SUM(total_amount) as revenue FROM sales GROUP BY sale_date ORDER BY sale_date ASC"
        elif "region" in query_lower:
            return "SELECT region, SUM(total_amount) as revenue FROM sales GROUP BY region"
        elif "notebook" in query_lower:
            return "SELECT SUM(quantity) as notebooks_sold FROM sales JOIN products ON sales.product_id = products.id WHERE products.name = 'Notebook'"
        else:
            return "CANNOT_ANSWER"
    
    prompt = f"""You are a helpful data analyst AI. 
Given the following database schema:

{schema}

Translate the following user question into a valid SQLite SQL query.
Requirements:
1. Return ONLY the raw SQL query. No markdown formatting, no explanations. 
2. If the user question cannot be answered using the provided schema, return exactly the string "CANNOT_ANSWER".
3. Write optimized, secure SELECT statements only. Never use DROP, DELETE, UPDATE, INSERT, or ALTER.
4. Be smart about data types. 'sale_date' is a YYYY-MM-DD string.

User Question: "{query}"
"""
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        result = response.text.strip()
        # Remove markdown ticks if the model accidentally included them
        if result.startswith("```sql"):
            result = result[6:]
        if result.startswith("```"):
            result = result[3:]
        if result.endswith("```"):
            result = result[:-3]
            
        return result.strip()
    except Exception as e:
        print(f"LLM Error: {e}")
        return "CANNOT_ANSWER"

import sqlite3
from sqlalchemy import text
from typing import List, Dict, Any, Tuple
from database import engine

def analyze_and_infer_chart_type(data: List[Dict[str, Any]]) -> str:
    """
    Infers the best chart type given the structure of the data.
    kpi: 1 row, 1 numeric column
    pie: multiple rows, 1 string/categorical column, 1 numeric column (usually percentages/parts of a whole)
    bar: multiple rows, categorical X-axis, numeric Y-axis
    line: multiple rows, temporal/sequential X-axis, numeric Y-axis
    table: anything else
    """
    if not data:
        return "table"
        
    num_rows = len(data)
    keys = list(data[0].keys())
    num_cols = len(keys)
    
    # 1. KPI (Single Value)
    if num_rows == 1 and num_cols == 1:
        val = data[0][keys[0]]
        if isinstance(val, (int, float)):
            return "kpi"
            
    # 2. Need at least 2 columns for basic charts
    if num_cols < 2:
        return "table"
        
    # Analyze data types of the first two columns (assuming X, Y)
    # This is a basic heuristic
    col1_is_str = isinstance(data[0][keys[0]], str)
    col2_is_num = isinstance(data[0][keys[1]], (int, float))
    
    if col1_is_str and col2_is_num:
        # Check if first column looks like a date/time
        first_val = data[0][keys[0]]
        # basic date check (e.g. 2023-10-01)
        import re
        if re.match(r'^\d{4}-\d{2}-\d{2}', first_val) or 'date' in keys[0].lower() or 'month' in keys[0].lower() or 'year' in keys[0].lower():
            return "line"
        
        # If limited rows, pie might make sense, else bar
        if num_rows <= 7 and ('percent' in keys[1].lower() or 'share' in keys[1].lower()):
            return "pie"
            
        return "bar"
        
    # Fallback
    return "table"

def execute_safe_query(sql: str) -> Tuple[List[Dict[str, Any]], str, str]:
    """
    Executes a SELECT query safely, returning data, chart type, and error message.
    """
    if "CANNOT_ANSWER" in sql:
        return [], "none", "I cannot answer this question based on the available data."
        
    # Extra safety check against destructive operations
    sql_upper = sql.upper()
    forbidden_keywords = ['INSERT ', 'UPDATE ', 'DELETE ', 'DROP ', 'ALTER ', 'TRUNCATE ', 'REPLACE ']
    if any(keyword in sql_upper for keyword in forbidden_keywords):
        return [], "none", "Query rejected due to security constraints."
        
    try:
        with engine.connect() as conn:
            result = conn.execute(text(sql))
            rows = result.mappings().fetchall()
            data = [dict(row) for row in rows]
            
            chart_type = analyze_and_infer_chart_type(data)
            return data, chart_type, ""
            
    except Exception as e:
        return [], "none", f"Database execution error: {str(e)}"

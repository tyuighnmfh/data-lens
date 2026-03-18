from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional

from database import init_db, get_schema_definition
from llm import generate_sql_from_nl
from services import execute_safe_query

app = FastAPI(title="Conversational BI API")

# Configure CORS for Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    question: str

class QueryResponse(BaseModel):
    status: str
    chart_type: str
    data: List[Dict[str, Any]]
    metadata: Dict[str, Any]
    message: Optional[str] = None

@app.on_event("startup")
def on_startup():
    init_db()

@app.post("/api/query", response_model=QueryResponse)
def handle_query(request: QueryRequest):
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")
        
    # 1. Get database schema
    schema = get_schema_definition()
    
    # 2. Translate NL -> SQL
    sql_query = generate_sql_from_nl(question, schema)
    
    # 3. Execute query and infer chart
    data, chart_type, error_msg = execute_safe_query(sql_query)
    
    if error_msg:
        return QueryResponse(
            status="error",
            chart_type="none",
            data=[],
            metadata={"generated_sql": sql_query},
            message=error_msg
        )
        
    # Success response
    return QueryResponse(
        status="success",
        chart_type=chart_type,
        data=data,
        metadata={"generated_sql": sql_query},
        message=None
    )

@app.get("/api/health")
def health_check():
    return {"status": "ok"}

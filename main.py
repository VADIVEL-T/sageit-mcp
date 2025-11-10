from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Sage IT MCP Server")

# ---- Static content ----
about = {
    "company": "Sage IT Inc.",
    "founded": 2003,
    "description": "Sage IT Inc. provides Digital Transformation, Cloud, Integration, and AI-based business solutions.",
    "website": "https://www.sageitinc.com"
}

services = [
    "AI Development",
    "Boomi Integration",
    "Cloud Modernization",
    "Data Analytics",
    "Enterprise Automation"
]

industries = ["Banking", "Insurance", "Telecom", "E-commerce"]

# ---- Routes ----
@app.get("/")
def root():
    return {"status": "ok", "message": "Sage IT MCP server is running locally!"}

@app.get("/about")
def get_about():
    return about

@app.get("/services")
def get_services():
    return {"services": services}

@app.get("/industries")
def get_industries():
    return {"industries": industries}

@app.get("/schema.json")
def schema():
    return {
        "name": "Sage IT MCP",
        "description": "Local MCP server with static and dynamic answers.",
        "endpoints": ["/about", "/services", "/industries", "/query?q="]
    }

@app.get("/query")
def query(q: str):
    q_lower = q.lower()
    response = []

    # Match question type
    if "about" in q_lower or "company" in q_lower:
        response.append({"type": "about", "content": about})
    if "service" in q_lower:
        response.append({"type": "services", "content": services})
    if "industry" in q_lower:
        response.append({"type": "industries", "content": industries})

    # Fallback summary if nothing matched
    if not response:
        summary = (
            "Sage IT is a technology solutions company providing digital transformation, "
            "AI, and integration services across industries like banking, insurance, and telecom."
        )
        response.append({"type": "summary", "content": summary})

    return JSONResponse({"query": q, "answers": response})

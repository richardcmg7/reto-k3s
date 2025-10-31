from fastapi import FastAPI, Query
from pydantic import BaseModel

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/validate-age")
def validate_age(age: int = Query(..., ge=0, le=120)):
    if age < 18:
        return {"valid": False, "message": "Menor de edad"}
    return {"valid": True, "message": "Mayor de edad"}

class EmailRequest(BaseModel):
    email: str

@app.post("/validate-email")
def validate_email(req: EmailRequest):
    import re
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    if re.match(pattern, req.email):
        return {"valid": True, "message": "Email válido"}
    return {"valid": False, "message": "Email inválido"}

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import hashlib
import time

app = FastAPI(title="BitLog Pharma Integrity API")

@app.middleware("http")
async def mark_demo(request, call_next):
    response = await call_next(request)
    response.headers["X-Vitharn-Demo"] = "synthetic"
    return response


class Batch(BaseModel):
    id: str
    medicine_name: str
    manufacturer: str
    expiry: str
    status: str

# Simulated secure blockchain ledger
LEDGER = {
    "BATCH-9021": {
        "id": "BATCH-9021",
        "medicine": "Vitar-C Forte",
        "origin": "Mumbai, India",
        "journey": [
            {"loc": "Manufacturing Plant", "time": "2026-01-10", "sign": "verified"},
            {"loc": "Regional Distribution", "time": "2026-02-15", "sign": "verified"},
            {"loc": "Retail Pharmacy", "time": "2026-03-22", "sign": "verified"}
        ],
        "integrity_hash": "0x7a4...e1"
    }
}

@app.get("/verify/{batch_id}")
async def verify_batch(batch_id: str):
    if batch_id not in LEDGER:
        raise HTTPException(status_code=404, detail="Sample batch not found")
    
    return {
        "status": "demo_match",
        "simulation": True,
        "data": LEDGER[batch_id],
        "verification_time": time.time()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8018)

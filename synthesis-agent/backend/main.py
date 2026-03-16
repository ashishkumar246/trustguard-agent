from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from trust_engine import calculate_trust_score

app = FastAPI()

# Allow frontend to call backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Agent Trust API is running"}

@app.post("/verify-agent")
def verify_agent(agent: dict):

    score, breakdown = calculate_trust_score(agent)

    if score >= 80:
        status = "Trusted"
    elif score >= 60:
        status = "Caution"
    else:
        status = "Risky"

    return {
        "trust_score": score,
        "status": status,
        "breakdown": breakdown
    }
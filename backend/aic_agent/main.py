from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel
from .stripe_api import create_customer_and_subscription

class SubscriptionRequest(BaseModel):
    email: str
    payment_method_id: str

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "AI College Counselor API"}

@app.post("/create-subscription")
async def create_subscription(request: SubscriptionRequest):
    """Creates a new Stripe subscription."""
    subscription = create_customer_and_subscription(request.email, request.payment_method_id)
    return {"subscription": subscription}


if __name__ == "__main__":
    uvicorn.run(
        "backend.aic_agent.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="debug",
    )

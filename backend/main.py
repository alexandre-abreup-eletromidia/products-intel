from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .db import engine, Base, get_db
from .models import Product, Conversation
from .orchestrator import ProductOrchestrator
from pydantic import BaseModel
from typing import List, Optional

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Product Intelligence Chat API")

# CORS for local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class ProductResponse(BaseModel):
    id: int
    name: Optional[str]
    price: Optional[float]
    currency: Optional[str]
    supplier: Optional[str]
    source_url: Optional[str]

    class Config:
        orm_mode = True

@app.post("/chat")
async def chat(request: ChatRequest, db: Session = Depends(get_db)):
    orchestrator = ProductOrchestrator(db)
    result = await orchestrator.process_chat(request.message)
    
    # Save conversation history
    conv = Conversation(
        user_message=request.message,
        system_response=result["text"]
    )
    db.add(conv)
    db.commit()
    
    return result

@app.get("/products", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).order_by(Product.created_at.desc()).limit(50).all()

@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(Conversation).order_by(Conversation.created_at.desc()).limit(20).all()

@app.get("/health")
def health():
    return {"status": "ok"}

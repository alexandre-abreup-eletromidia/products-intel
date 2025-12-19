from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from .db import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    category = Column(String, nullable=True)
    description = Column(Text, nullable=True)
    voltage = Column(String, nullable=True)
    current = Column(String, nullable=True)
    power = Column(String, nullable=True)
    price = Column(Float, nullable=True)
    currency = Column(String, nullable=True)
    supplier = Column(String, nullable=True)
    country = Column(String, nullable=True)
    datasheet_url = Column(String, nullable=True)
    source_url = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user_message = Column(Text)
    system_response = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

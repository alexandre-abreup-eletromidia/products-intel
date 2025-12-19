from .firecrawl_client import FirecrawlClient
from .models import Product as ProductModel
from sqlalchemy.orm import Session
from typing import List, Dict, Any
import json

class ProductOrchestrator:
    def __init__(self, db: Session):
        self.db = db
        self.firecrawl = FirecrawlClient()

    async def process_chat(self, user_message: str) -> Dict[str, Any]:
        """
        Main logic to process user intent and return products + response.
        """
        # In a real scenario, you'd use an LLM here to analyze the prompt.
        # For this MVP, we will use the user message as a direct search query.
        
        products_data = self.firecrawl.search_and_scrape(user_message)
        
        saved_products = []
        for p in products_data:
            db_product = ProductModel(
                name=p.get("product_name"),
                description=p.get("description"),
                voltage=p.get("voltage"),
                current=p.get("current"),
                power=p.get("power"),
                price=p.get("price"),
                currency=p.get("currency"),
                supplier=p.get("supplier"),
                country=p.get("country"),
                datasheet_url=p.get("datasheet_url"),
                source_url=p.get("source_url")
            )
            self.db.add(db_product)
            saved_products.append(p)
            
        self.db.commit()
        
        # Build conversational response
        if not saved_products:
            response_text = f"I couldn't find any products matching '{user_message}' at the moment."
        else:
            response_text = f"I found {len(saved_products)} products related to '{user_message}'. Here are the top results:"
            
        return {
            "text": response_text,
            "products": saved_products
        }

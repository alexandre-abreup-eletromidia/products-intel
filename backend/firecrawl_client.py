from firecrawl import FirecrawlApp
import os
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

class FirecrawlClient:
    def __init__(self):
        api_key = os.getenv("FIRECRAWL_API_KEY")
        if not api_key:
            raise ValueError("FIRECRAWL_API_KEY not found in environment variables")
        self.app = FirecrawlApp(api_key=api_key)

    def search_and_scrape(self, query: str) -> List[Dict[str, Any]]:
        """
        Search for products and scrape details using Firecrawl.
        """
        # Search for relevant URLs
        search_result = self.app.search(query, limit=5)
        
        products = []
        for item in search_result.get("data", []):
            url = item.get("url")
            if not url:
                continue
                
            # Define the schema for extraction
            extraction_schema = {
                "type": "object",
                "properties": {
                    "product_name": {"type": "string"},
                    "description": {"type": "string"},
                    "voltage": {"type": "string"},
                    "current": {"type": "string"},
                    "power": {"type": "string"},
                    "price": {"type": "number"},
                    "currency": {"type": "string"},
                    "supplier": {"type": "string"},
                    "country": {"type": "string"},
                    "datasheet_url": {"type": "string"}
                }
            }
            
            try:
                # Scrape and extract structured data
                scrape_result = self.app.scrape_url(
                    url, 
                    params={
                        "formats": ["extract"],
                        "extract": {"schema": extraction_schema}
                    }
                )
                
                if scrape_result.get("success") and "extract" in scrape_result:
                    data = scrape_result["extract"]
                    data["source_url"] = url
                    products.append(data)
            except Exception as e:
                print(f"Error scraping {url}: {e}")
                
        return products

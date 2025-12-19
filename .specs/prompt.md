Perfeito. Abaixo está um **prompt pronto, direto e otimizado** para você **colar no Antigravity IDE** e gerar o app completo conforme definimos: **leve, chat-first, dockerizado, usando Firecrawl**.

O prompt já está escrito no **estilo que IDEs agentivas entendem bem** (escopo claro, stack definida, entregáveis explícitos).

---

# PROMPT – Antigravity IDE

### Project: **Product Intelligence Chat (Lightweight Docker App)**

---

## Objective

Create a **lightweight, chat-based web application** for **product intelligence and web scraping**, focused on **engineering and product development teams**.

The app must:

* Work as a **chat interface** (ChatGPT-style UX)
* Collect product data from **websites without filters**, including **Chinese and foreign sites**
* Use **Firecrawl API** for search, crawl and scrape
* Normalize and structure product data automatically
* Run **entirely in Docker** using `docker-compose`
* Be **low resource**, simple to deploy and maintain

---

## Architecture (Simple & Modular)

Frontend (SPA, chat UI)
↕ REST API
Backend (FastAPI – Orchestrator + AI logic)
↕
Firecrawl API (external)
↕
SQLite database (local, lightweight)

---

## Tech Stack (MANDATORY)

### Backend

* Python 3.11
* FastAPI
* Requests / HTTPX
* SQLite (via SQLAlchemy or raw SQL)
* Pydantic models
* `.env` for secrets

### Frontend

* Static SPA
* HTML + Tailwind CSS
* Alpine.js **or** minimal vanilla JS
* Chat-style interface (single input, message stream, product cards)

### Infrastructure

* Docker
* Docker Compose
* Nginx (frontend serving)

---

## Firecrawl Integration

Implement Firecrawl usage for:

1. **Search** – discover relevant product pages when sites have no filters
2. **Scrape** – extract product pages
3. **Extract** – use schema-based extraction to generate structured JSON

### Required extracted fields:

* Product name
* Description
* Voltage / Current / Power (when available)
* Price
* Currency
* Supplier
* Country
* Datasheet URL
* Product page URL

Normalize:

* Currency (USD, CNY → BRL optional)
* Units (inch → mm)
* Language (CN/EN → PT-BR optional)

---

## Backend Logic

Create an **AI Orchestrator** that:

* Receives user chat input
* Understands product intent
* Builds Firecrawl queries dynamically
* Executes scraping
* Cleans and structures results
* Returns:

  * Conversational text response
  * Structured product cards (JSON)

### API Endpoints

```http
POST /chat
GET  /products
POST /favorites
GET  /history
```

---

## Chat UX Requirements

* ChatGPT-style layout
* Messages aligned left/right
* System messages (e.g. “Searching products…”)
* Product cards displayed inline in chat
* Clickable links to product pages and datasheets
* Dark/light mode optional

---

## Database Schema (SQLite)

### Products table

```
id
name
category
voltage
current
power
price
currency
supplier
country
datasheet_url
source_url
created_at
```

### Conversations table

```
id
user_message
system_response
created_at
```

---

## Docker Requirements

Generate:

* Backend Dockerfile
* Frontend Dockerfile
* `docker-compose.yml`

### Must run with:

```bash
docker compose up -d
```

Expose:

* Frontend: port 3000
* Backend: port 8000

---

## Project Structure

```
product-intelligence-chat/
├── backend/
│   ├── main.py
│   ├── firecrawl_client.py
│   ├── orchestrator.py
│   ├── models.py
│   ├── db.py
│   └── Dockerfile
├── frontend/
│   ├── index.html
│   ├── app.js
│   └── Dockerfile
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Additional Requirements

* Code must be **clean, readable and commented**
* No heavy frameworks or unnecessary services
* Focus on **speed, simplicity and maintainability**
* Include a basic README with setup instructions

---

## Final Output Expected

A **fully working MVP**, dockerized, that allows a user to:

* Open a browser
* Chat about product needs
* Automatically scrape and discover products
* Receive structured product intelligence in chat form

---

### END OF PROMPT

---

Se quiser, posso:

* Ajustar o prompt para **gerar código ainda mais minimalista**
* Adaptar para **LLM local (Ollama)**
* Criar uma **versão multi-usuário**
* Otimizar para rodar em **Orange Pi / máquinas fracas**

É só dizer o próximo passo.

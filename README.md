# Product Intelligence Chat

A lightweight, chat-based web application for product intelligence and web scraping, focused on engineering and product development teams.

## Tech Stack
- **Backend:** FastAPI (Python 3.11), SQLAlchemy, Firecrawl SDK
- **Frontend:** HTML5, Tailwind CSS, Alpine.js
- **Database:** SQLite
- **Infrastructure:** Docker & Docker Compose

## Getting Started

### 1. Prerequisites
- Docker & Docker Compose
- Firecrawl API Key ([get one here](https://firecrawl.dev))

### 2. Setup
1. Clone the repository.
2. Create a `.env` file based on `.env.example`:
   ```bash
   cp .env.example .env
   ```
3. Fill in your `FIRECRAWL_API_KEY` in the `.env` file.

### 3. Run the App
```bash
docker compose up -d
```

### 4. Access
- **Frontend:** [http://localhost:3000](http://localhost:3000)
- **API Documentation:** [http://localhost:8000/docs](http://localhost:8000/docs)

## Features
- Chat-first UX for product inquiries.
- Automated web scraping using Firecrawl.
- Structured data extraction (Voltage, Current, Power, Price, etc.).
- SQLite persistence for search history and discovered products.

## Structure
- `/backend`: FastAPI orchestrator and scraping logic.
- `/frontend`: Minimalist SPA chat interface.
- `docker-compose.yml`: Service orchestration.

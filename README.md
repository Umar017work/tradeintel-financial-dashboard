<div align="center">

![TradeIntel Banner](static/images/banner.png)

# TradeIntel — Trading Intelligence Dashboard

**A production-grade financial dashboard built with Python & Flask.**  
Consuming live market data and financial news from multiple REST APIs with enterprise-level resilience patterns.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![SQLite](https://img.shields.io/badge/SQLite-Watchlist-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

[Live Demo](#) · [Features](#-features) · [Install](#-installation) · [Architecture](#️-architecture)

</div>

---

## 📌 Project Overview

TradeIntel is a **fintech portfolio project** that demonstrates production-ready API integration practices. It aggregates real-time financial news from [NewsAPI](https://newsapi.org) and live market quotes from [Alpha Vantage](https://www.alphavantage.co), presenting them through a sleek, dark-mode dashboard.

The focus is on **backend engineering quality** — the resilience layer, rate-limit handling, retry logic, logging, and clean service architecture are all designed to showcase skills applicable to real trading technology environments.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📰 **Live News Feed** | Paginated financial headlines from NewsAPI with query-based filtering |
| 📈 **Market Quotes** | Real-time price & change data for stocks, forex pairs, and crypto |
| ⭐ **Persistent Watchlist** | SQLite-backed watchlist — survives server restarts |
| 🔄 **Retry + Backoff** | Exponential backoff (1s → 2s → 4s) on transient server errors |
| 🚦 **Rate Limit Detection** | Detects HTTP 429 and provider-specific "Note"/"Information" messages |
| 📋 **Structured Logging** | Timestamped file + console logs for every API request and retry |
| 🔗 **URL State Sync** | Search query and page number persist in the browser URL |
| 📱 **Responsive Layout** | Sidebar collapses gracefully on smaller viewports |
| 🔑 **Secure Config** | All secrets via `.env`, never hardcoded |

---

## 📸 Screenshots

<div align="center">

### Dashboard Home
![Dashboard Home](static/screenshots/dashboard_home.png)

### Intelligence Feed & Search
![News Feed](static/screenshots/news_results.png)

### Market Data Cards
![Market Data](static/screenshots/market_data.png)

### Pagination Controls
![Pagination](static/screenshots/pagination.png)

### API Health & Rate Limit Handling
![API Status](static/screenshots/api_status.png)

### Error Handling
![Error Handling](static/screenshots/error_handling.png)

### Mobile Responsive View
![Mobile View](static/screenshots/mobile_view.png)

</div>

---

## 🏗️ Architecture

```mermaid
graph TD
    Browser["🌐 Client Browser"]
    Flask["⚗️ Flask Application (app.py)"]
    News["📰 NewsService"]
    Market["📈 MarketService"]
    Watchlist["⭐ WatchlistService"]
    DB["🗄️ SQLite (tradeintel.db)"]
    APIClient["♻️ APIClient (Retry/Backoff)"]
    NewsAPI["NewsAPI.org"]
    AlphaV["Alpha Vantage"]

    Browser <--> Flask
    Flask --> News
    Flask --> Market
    Flask --> Watchlist
    Watchlist <--> DB
    News --> APIClient
    Market --> APIClient
    APIClient --> NewsAPI
    APIClient --> AlphaV
```

### Directory Structure

```
tradeintel/
├── app.py                  # Flask routes & application entry point
├── config.py               # Centralised configuration (env vars)
├── requirements.txt
├── .env.example            # ← copy this to .env
│
├── services/
│   ├── api_client.py       # Base client: retry logic, rate-limit handling, logging
│   ├── news_service.py     # NewsAPI integration
│   ├── market_service.py   # Alpha Vantage integration
│   ├── watchlist_service.py# SQLite CRUD for watchlist symbols
│   └── database.py         # DB initialisation
│
├── templates/
│   └── index.html          # Single-page Jinja2 template
│
├── static/
│   ├── style.css           # Dark-mode CSS design system
│   ├── script.js           # Vanilla JS frontend engine
│   └── screenshots/        # README assets
│
├── tests/
│   └── test_api_client.py  # Unit tests for resilience layer
│
└── logs/
    └── app.log             # Runtime logs (gitignored)
```

---

## 🛠️ Technologies Used

| Layer | Technology |
|---|---|
| **Language** | Python 3.10+ |
| **Web Framework** | Flask 3.x |
| **HTTP Client** | Requests |
| **Database** | SQLite (via Python stdlib `sqlite3`) |
| **Config / Secrets** | python-dotenv |
| **Production Server** | Gunicorn |
| **Frontend** | Vanilla JS + CSS (no frameworks) |
| **News API** | NewsAPI.org |
| **Market API** | Alpha Vantage |
| **Fonts** | Google Fonts (Outfit) |

---

## 🚀 Installation

### Prerequisites
- Python 3.10 or later
- A free [NewsAPI key](https://newsapi.org/register)
- A free [Alpha Vantage key](https://www.alphavantage.co/support/#api-key)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/your-username/tradeintel.git
cd tradeintel

# 2. Create and activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Open .env in a text editor and fill in your API keys

# 5. Run the application
python app.py
```

Open your browser at **http://localhost:5000** 🎉

---

## 🔑 Environment Variables

Create a `.env` file in the project root (copy from `.env.example`):

| Variable | Required | Description |
|---|---|---|
| `ALPHA_VANTAGE_KEY` | ✅ Yes | Alpha Vantage API key for market quotes |
| `NEWS_API_KEY` | ✅ Yes | NewsAPI.org key for financial headlines |
| `DEBUG` | No | Flask debug mode (default: `True`) |
| `PORT` | No | Server port (default: `5000`) |
| `SECRET_KEY` | No | Flask session secret (change for production) |

> **Free Tier Limits:**  
> Alpha Vantage: 25 req/day · 5 req/min  
> NewsAPI: 100 req/day (developer plan)  
> TradeIntel gracefully handles these limits with user-friendly messages and automatic retry.

---

## 🌐 Deployment

Configure for Render, Railway, or any WSGI host:

1. Push to a GitHub repository
2. Connect repository to [Render.com](https://render.com) or [Railway.app](https://railway.app)
3. Add `ALPHA_VANTAGE_KEY` and `NEWS_API_KEY` as environment variables in the dashboard
4. Set the **start command** to:
   ```
   gunicorn app:app
   ```

---

## 🧠 Engineering Skills Demonstrated

### 1. Production REST API Consumption
Modular service layer (`NewsService`, `MarketService`) that normalises disparate JSON response schemas into a clean internal format consumed by the frontend.

### 2. Resilient HTTP Client
`APIClient` base class implements:
- **3 automatic retries** on 5xx server errors
- **Exponential backoff**: 1 s → 2 s → 4 s delays
- **429 / Rate-limit detection**: handles both standard HTTP 429 and provider-specific "Note" / "Information" fields unique to Alpha Vantage

### 3. Secure API Key Management
All credentials loaded exclusively from environment variables using `python-dotenv`. Startup validation warns when keys are missing; the app continues in degraded mode rather than crashing.

### 4. Persistent Data Layer (SQLite)
`WatchlistService` uses Python's built-in `sqlite3` module for zero-dependency CRUD operations. The database is created automatically on first run.

### 5. Stateful Frontend without a Framework
Vanilla JavaScript manages application state (search query, page number, watchlist), syncs state to the browser URL for shareability, and updates the DOM incrementally — no React/Vue/Angular.

### 6. Structured Logging & Observability
Every API request, retry, and rate-limit event is logged with timestamp, severity, and service name to both the console and `logs/app.log`.

### 7. Production Pagination
Implements query-synchronised, on-demand pagination respecting NewsAPI's 10-page maximum for free-tier keys.

---

## 📈 Future Improvements

- [ ] **Portfolio Tracker** — Real-time P&L for a user-defined set of holdings
- [ ] **WebSocket Prices** — Live streaming quotes without page refresh
- [ ] **User Accounts** — Secure authentication for personalised watchlists
- [ ] **PostgreSQL Migration** — Replace SQLite for multi-user production deployment
- [ ] **Caching Layer** — Redis-backed response cache to reduce API round-trips
- [ ] **CI / CD Pipeline** — GitHub Actions for automated test runs on push

---

## 🧪 Running Tests

```bash
# From the tradeintel/ directory:
python -m pytest tests/test_api_client.py -v
```

The test suite covers the core resilience engine:
- ✅ Retry on 5xx errors (4 total calls: 1 initial + 3 retries)
- ✅ No retry on 4xx authentication failures
- ✅ 429 rate-limit detection with correct sleep duration
- ✅ `simulate_429` flag bypasses network entirely
- ✅ `_handle_error` format consistency

---

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">

**Built by [Your Name](https://github.com/your-username) · Portfolio Project**

*If you found this useful, please ⭐ star the repository!*

</div>

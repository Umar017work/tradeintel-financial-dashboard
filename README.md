<div align="center">

![TradeIntel Banner](static/images/banner.png)

# TradeIntel — Advanced Trading Intelligence Dashboard

**A high-performance financial intelligence platform built with Python and Flask.**  
TradeIntel aggregates real-time market data and global financial news, providing a unified dashboard for informed trading decisions.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![SQLite](https://img.shields.io/badge/SQLite-Watchlist-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

[Live Demo](#) · [Features](#-features) · [Installation](#-installation) · [Architecture](#-architecture) · [Skills Demonstrated](#-skills-demonstrated)

</div>

---

## 📌 Project Overview

TradeIntel is a production-grade fintech dashboard designed to demonstrate robust API integration, state management, and resilient backend architecture. It bridges the gap between raw data and actionable intelligence by consuming live feeds from **Alpha Vantage** and **NewsAPI**.

The project focuses on **resilience** — implementing exponential backoff, rate-limit sensing, and graceful degradation to ensure the dashboard remains functional even under heavy load or API constraints.

---

## ✨ Features

- 📰 **Intelligence Feed**: Real-time financial news with paginated results and query-based filtering.
- 📈 **Market Insights**: Live price quotes and performance metrics for stocks, forex, and cryptocurrency.
- ⭐ **Persistent Watchlist**: SQLite-backed watchlist that synchronizes across sessions.
- 🔄 **Auto-Resilience**: Intelligent retry logic with exponential backoff for transient API failures.
- 🚦 **Rate Limit Handling**: Proactive detection of provider-specific rate limits with user-friendly fallback states.
- 🔗 **Deep Linking**: Search queries and pagination state are synchronized with the browser URL.
- 📱 **Adaptive UI**: High-contrast dark mode with a responsive sidebar for mobile and desktop viewports.
- 🔑 **Enterprise Security**: Zero-secret architecture utilizing environment variables for all sensitive keys.

---

## 📸 Screenshots

### Home Dashboard
![Home Dashboard](static/screenshots/dashboard_home.png)

### Search & Intelligence Results
![Search Results](static/screenshots/search_results.png)

### Market Data & Watchlist
<div align="center">
  <img src="static/screenshots/market_cards.png" width="48%" />
  <img src="static/screenshots/watchlist_sidebar.png" width="48%" />
</div>

### Pagination & Navigation
![Pagination](static/screenshots/pagination_controls.png)

### Resilience & Error Handling
*Graceful degradation when API limits are reached*
![Error Handling](static/screenshots/error_handling.png)

---

## 🏗️ Architecture

```mermaid
graph TD
    Browser["🌐 Client Browser (Vanilla JS)"]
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

```text
tradeintel/
├── app.py                  # Main Flask entry point and API routes
├── config.py               # Centralized configuration management
├── services/               # Modular service layer
│   ├── api_client.py       # Base client with retry/backoff logic
│   ├── news_service.py     # NewsAPI integration logic
│   ├── market_service.py   # Alpha Vantage integration logic
│   └── watchlist_service.py # SQLite CRUD operations
├── static/                 # Frontend assets (CSS, JS, Screenshots/Banner)
├── templates/              # HTML templates (Jinja2)
├── tests/                  # Automated test suites
└── requirements.txt        # Python dependencies
```

---

## 🛠️ Technologies Used

| Layer | Technology |
|---|---|
| **Backend** | Python 3.10+, Flask 3.x, Gunicorn |
| **Data Layer** | SQLite3, Pathlib |
| **APIs** | NewsAPI, Alpha Vantage |
| **Resilience** | Requests, Exponential Backoff |
| **Frontend** | Vanilla JavaScript, CSS3 (Modern Grid/Flexbox) |
| **Typography** | Google Fonts (Outfit) |

---

## 🚀 Installation

### Prerequisites
- Python 3.10 or later
- [NewsAPI Key](https://newsapi.org/register) (Free)
- [Alpha Vantage Key](https://www.alphavantage.co/support/#api-key) (Free)

### Fresh Clone Setup

```bash
# 1. Clone the repository
git clone https://github.com/your-username/tradeintel.git
cd tradeintel

# 2. Setup Virtual Environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate

# 3. Install Dependencies
pip install -r requirements.txt

# 4. Configure Environment
cp .env.example .env
# Open .env and add your API keys:
# NEWS_API_KEY=your_key_here
# ALPHA_VANTAGE_KEY=your_key_here

# 5. Run Application
python app.py
```

Open **http://localhost:5000** to see TradeIntel in action.

---

## 🔑 Environment Variables

| Variable | Required | Default | Description |
|---|---|---|---|
| `ALPHA_VANTAGE_KEY` | Yes | - | Your Alpha Vantage API Key |
| `NEWS_API_KEY` | Yes | - | Your NewsAPI.org API Key |
| `DEBUG` | No | `True` | Flask Debug Mode |
| `PORT` | No | `5000` | Server Port |
| `SECRET_KEY` | No | `trade-intel...` | Flask session secret |

---

## 🧠 Skills Demonstrated

1. **Production-Grade API Integration**: Decoupled service layer that handles heterogeneous JSON schemas from multiple providers.
2. **Resilience Engineering**: Implementation of the Retry pattern with exponential backoff to handle transient network errors.
3. **Graceful Degradation**: UI/UX design that responds to rate limits by providing fallback data rather than hard errors.
4. **Clean Architecture**: Separation of concerns between the API client, domain services, and the presentation layer.
5. **State Synchronization**: Maintaining application state (filters, pagination) through URL parameters without a frontend framework.
6. **Security Best Practices**: Decoupling secrets from source code through strictly enforced environment variable patterns.

---

## 📈 Future Improvements

- [ ] **Portfolio Simulations**: Real-time P&L tracking for simulated holdings.
- [ ] **Technical Analysis Charts**: Interactive Candlestick charts using Plotly/Chart.js.
- [ ] **User Auth**: Secure authentication for multi-user watchlist management.
- [ ] **Redis Caching**: Performance optimization for frequently accessed market data.
- [ ] **CI/CD Pipeline**: GitHub Actions for automated testing and deployment.

---

## 🧪 Testing

Run the test suite using `pytest`:

```bash
python -m pytest tests/
```

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

<div align="center">

**Developed as a Portfolio Project by [Your Name]**  
*Showcasing backend expertise and full-stack integration.*

[GitHub](https://github.com/your-username) · [LinkedIn](https://linkedin.com/in/your-profile)

</div>
irely
- ✅ `_handle_error` format consistency

---

## 📄 License

This project is licensed under the MIT License.

---

<div align="center">

**Built by [Your Name](https://github.com/your-username) · Portfolio Project**

*If you found this useful, please ⭐ star the repository!*

</div>

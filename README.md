<div align="center">

![TradeIntel Banner](static/images/banner.png)

# TradeIntel — Advanced Trading Intelligence Dashboard

**A high-performance financial intelligence platform and portfolio project demonstrating production-grade backend engineering.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![SQLite3](https://img.shields.io/badge/SQLite-Watchlist-003B57?style=flat-square&logo=sqlite&logoColor=white)](https://sqlite.org)
[![MIT License](https://img.shields.io/badge/License-MIT-green.svg?style=flat-square)](LICENSE)

[Live Demo](#) · [Key Features](#-key-features) · [Skills Demonstrated](#-skills-demonstrated) · [Architecture](#-architecture)

</div>

---

## ⚡ 30-Second Summary

TradeIntel is a **resilient financial intelligence hub** that aggregates real-time market data (Alpha Vantage) and global news (NewsAPI) into a unified, high-refresh dashboard. Built with a "resilience-first" mindset, it features a custom-built service layer that handles rate-limiting, network instability, and complex JSON normalization—patterns critical for real-world trading technology.

---

## 📸 Visual Preview

<div align="center">
  <img src="static/screenshots/dashboard_home.png" width="90%" alt="TradeIntel Home Dashboard">
</div>

<div align="center">
  <img src="static/screenshots/search_results.png" width="48%" alt="Search & News">
  <img src="static/screenshots/error_handling.png" width="48%" alt="Resilience Fallback">
</div>

*Visualizing data flows from multiple REST providers with a premium, low-latency UI.*

---

## 🧠 Skills Demonstrated

This project directly implements technical requirements found in senior fintech and backend engineering roles:

- **REST API Consumption**: Integration with disparate third-party providers using a decoupled service architecture.
- **Authentication Token Management**: Secure, environment-based credential injection with runtime validation.
- **Pagination**: Query-synchronized, on-demand pagination logic that maintains state across complex search filters.
- **Retry Logic**: Automated task retries with **Exponential Backoff** (1s → 2s → 4s) for high reliability.
- **Rate Limiting**: Proactive detection of HTTP 429 and provider-specific "Information" warnings with user-friendly fallback states.
- **Error Handling**: Comprehensive backend error mapping that translates low-level network failures into actionable user feedback.
- **Database Integration**: Persistent data layer using **SQLite3** for persistent user watchlists and application state.
- **Automated Testing**: Unit test suite covering core resilience logic and API client reliability using `pytest`.
- **Python Backend Development**: Clean, modular application structure using Flask 3.x with a focus on concern separation.

---

## ✨ Key Features

- 📰 **Intelligence Feed**: Real-time financial headlines with stateful search.
- 📈 **Market Insights**: Live price quotes for Stocks, Forex, and Crypto pairs.
- ⭐ **Symbol Watchlist**: Persistent SQLite database to track favorite instruments.
- 🔄 **Auto-Resilience**: Custom `APIClient` that survives network blips and provider rate-caps.
- 🔗 **Deep Linking**: URL-synchronized state—share search results simply by copying the URL.
- 📱 **Adaptive Design**: Premium dark-mode interface optimized for desktop and mobile devices.

---

## 🏗️ Architecture

The backend follows a **Modular Service Architecture**:

- `app.py`: Clean routing layer focusing on request handling.
- `services/api_client.py`: The resilience engine (Retries, Backoff, Rate-limit detection).
- `services/news_service.py` & `market_service.py`: Domain-specific API normalization.
- `services/watchlist_service.py`: Database CRUD operations.

---

## 🚀 Quick Start

1. **Clone & Install**:
   ```bash
   git clone https://github.com/Umar017work/tradeintel-financial-dashboard.git
   cd tradeintel-financial-dashboard
   pip install -r requirements.txt
   ```
2. **Environment**:
   Copy `.env.example` to `.env` and add your [Alpha Vantage](https://www.alphavantage.co/) & [NewsAPI](https://newsapi.org/) keys.
3. **Launch**:
   ```bash
   python app.py
   ```

---

## 📄 Contact & Socials

**Developed by [Your Name]**  
[LinkedIn](https://linkedin.com/in/your-profile) · [GitHub Portfolio](https://github.com/your-username) · [Email](mailto:your-email@example.com)

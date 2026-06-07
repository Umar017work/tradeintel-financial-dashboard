/**
 * TradeIntel Frontend Engine
 */

document.addEventListener('DOMContentLoaded', () => {
    const state = {
        query: 'Financial Markets',
        newsPage: 1,
        symbol: null,
        loadingNews: false,
        loadingMarket: false,
        watchlist: []
    };

    // DOM Elements
    const marketGrid = document.getElementById('marketGrid');
    const newsGrid = document.getElementById('newsGrid');
    const searchInput = document.getElementById('searchInput');
    const searchBtn = document.getElementById('searchBtn');
    const loader = document.getElementById('loading');
    const errorBar = document.getElementById('errorBar');
    const prevBtn = document.getElementById('prevBtn');
    const nextBtn = document.getElementById('nextBtn');
    const pageInfo = document.getElementById('pageInfo');
    const pager = document.getElementById('pager');
    const navButtons = document.querySelectorAll('.nav-menu button');
    const currentFilterTxt = document.getElementById('currentFilter');
    const newsStatus = document.getElementById('newsStatus');
    const avStatus = document.getElementById('avStatus');
    const watchlistItems = document.getElementById('watchlistItems');

    /**
     * Initial Load - Read state from URL if present
     */
    function init() {
        const params = new URLSearchParams(window.location.search);
        if (params.has('q')) state.query = params.get('q');
        if (params.has('page')) state.newsPage = parseInt(params.get('page'));
        
        if (state.query !== 'Financial Markets') {
            currentFilterTxt.textContent = `Analysis for: ${state.query}`;
            searchInput.value = state.query;
        }

        fetchNews();
        fetchWatchlist();
        // Load default symbols
        ['AAPL', 'BTC', 'EURUSD'].forEach(s => fetchMarketData(s, true));
    }

    /**
     * Updates the browser URL to reflect current search state
     */
    function updateURL() {
        const url = new URL(window.location);
        url.searchParams.set('q', state.query);
        url.searchParams.set('page', state.newsPage);
        window.history.pushState({}, '', url);
    }

    /**
     * Fetch Market Data (Alpha Vantage)
     */
    async function fetchMarketData(symbol, isInitial = false) {
        try {
            const resp = await fetch(`/api/market/${symbol}`);
            const data = await resp.json();

            if (!data.success) {
                if (data.status_code === 429) {
                    avStatus.textContent = 'Rate Limited';
                    avStatus.className = 'status limited';
                }
                if (!isInitial) showError(`Market: ${data.error}`);
                return;
            }

            avStatus.textContent = 'Connected';
            avStatus.className = 'status online';
            renderMarketCard(data);
        } catch (err) {
            console.error("Market Fetch Error", err);
        }
    }

    /**
     * Watchlist Sync
     */
    async function fetchWatchlist() {
        try {
            const resp = await fetch('/api/watchlist');
            const data = await resp.json();
            if (data.success) {
                state.watchlist = data.symbols;
                renderWatchlist();
                // Optionally auto-fetch updates for watchlist symbols
                state.watchlist.forEach(s => fetchMarketData(s, true));
            }
        } catch (err) {
            console.error("Watchlist Fetch Error", err);
        }
    }

    async function toggleWatch(symbol) {
        const isWatched = state.watchlist.includes(symbol);
        const method = isWatched ? 'DELETE' : 'POST';
        
        try {
            const resp = await fetch(`/api/watchlist/${symbol}`, { method });
            const data = await resp.json();
            if (data.success) {
                if (isWatched) {
                    state.watchlist = state.watchlist.filter(s => s !== symbol);
                } else {
                    state.watchlist.push(symbol);
                }
                renderWatchlist();
                
                // Update all cards with this symbol
                document.querySelectorAll(`.market-card[data-symbol="${symbol}"]`).forEach(card => {
                    const btn = card.querySelector('.watch-btn');
                    if (btn) {
                        const active = state.watchlist.includes(symbol);
                        btn.classList.toggle('active', active);
                        btn.textContent = active ? '★ Watched' : '☆ Watch';
                    }
                });
            }
        } catch (err) {
            console.error("Toggle Watch Error", err);
        }
    }

    /**
     * Fetch News (NewsAPI)
     */
    async function fetchNews() {
        if (state.loadingNews) return;
        
        state.loadingNews = true;
        loader.style.display = 'block';
        newsGrid.style.opacity = '0.3';
        hideError();

        // Sync URL with current state
        updateURL();

        try {
            const resp = await fetch(`/api/news?q=${encodeURIComponent(state.query)}&page=${state.newsPage}`);
            const data = await resp.json();

            if (!data.success) {
                if (data.status_code === 429) {
                    newsStatus.textContent = 'Rate Limited';
                    newsStatus.className = 'status limited';
                }
                throw new Error(data.error);
            }

            newsStatus.textContent = 'Connected';
            newsStatus.className = 'status online';
            renderNews(data.articles);
            updatePager(data.totalResults);
        } catch (err) {
            showError(`Intelligence: ${err.message}`);
            newsGrid.innerHTML = '';
        } finally {
            state.loadingNews = false;
            loader.style.display = 'none';
            newsGrid.style.opacity = '1';
        }
    }

    /**
     * UI Renderers
     */
    function renderMarketCard(data) {
        const change = parseFloat(data.change_percent);
        const isPos = change >= 0;
        const isWatched = state.watchlist.includes(data.symbol);
        
        // Check if card for this symbol already exists
        let card = document.querySelector(`.market-card[data-symbol="${data.symbol}"]`);
        
        const cardHtml = `
            <button class="watch-btn ${isWatched ? 'active' : ''}" data-symbol="${data.symbol}">
                ${isWatched ? '★ Watched' : '☆ Watch'}
            </button>
            <div class="symbol">${data.symbol}</div>
            <div class="price">$${parseFloat(data.price).toLocaleString(undefined, {minimumFractionDigits: 2})}</div>
            <div class="change">${isPos ? '+' : ''}${data.change_percent}</div>
            <div style="font-size: 0.7rem; color: var(--text-muted); margin-top: 0.5rem;">Update: ${data.last_updated}</div>
        `;

        if (card) {
            card.className = `market-card ${isPos ? 'pos' : 'neg'}`;
            card.innerHTML = cardHtml;
        } else {
            // Remove the placeholder if it's the first real card
            if (marketGrid.children.length === 1 && marketGrid.children[0].style.opacity === '0.5') {
                marketGrid.innerHTML = '';
            }
            
            const div = document.createElement('div');
            div.className = `market-card ${isPos ? 'pos' : 'neg'}`;
            div.setAttribute('data-symbol', data.symbol);
            div.innerHTML = cardHtml;
            marketGrid.prepend(div); // New searches go to top
            card = div;
        }

        // Add event listener to watch button
        card.querySelector('.watch-btn').addEventListener('click', (e) => {
            e.stopPropagation();
            toggleWatch(data.symbol);
        });
    }

    function renderWatchlist() {
        watchlistItems.innerHTML = state.watchlist.map(s => `
            <li data-symbol="${s}">
                <span class="watch-sym" style="cursor: pointer;">${s}</span>
                <span class="watch-del">✕</span>
            </li>
        `).join('');

        // Listeners for watchlist items
        watchlistItems.querySelectorAll('li').forEach(li => {
            const sym = li.getAttribute('data-symbol');
            li.querySelector('.watch-sym').addEventListener('click', () => {
                searchInput.value = sym;
                searchBtn.click();
            });
            li.querySelector('.watch-del').addEventListener('click', (e) => {
                e.stopPropagation();
                toggleWatch(sym);
            });
        });
    }

    function renderNews(articles) {
        if (!articles || articles.length === 0) {
            newsGrid.innerHTML = '<p style="grid-column: 1/-1; text-align: center;">No intelligence found for this criteria.</p>';
            pager.style.display = 'none';
            return;
        }

        newsGrid.innerHTML = articles.map(a => `
            <article class="news-card">
                ${a.urlToImage ? `<img src="${a.urlToImage}" class="news-img" alt="News">` : '<div class="news-img"></div>'}
                <div class="news-body">
                    <div class="news-source">${a.source.name}</div>
                    <div class="news-title">${a.title}</div>
                    <p class="news-desc">${a.description || 'Access full report for details.'}</p>
                    <div class="news-footer">
                        <span>${new Date(a.publishedAt).toLocaleDateString()}</span>
                        <a href="${a.url}" target="_blank" class="news-link">Full Report →</a>
                    </div>
                </div>
            </article>
        `).join('');
        pager.style.display = 'flex';
    }

    function updatePager(total) {
        const maxPages = Math.min(Math.ceil(total / 12), 10); // NewsAPI limit
        pageInfo.textContent = `Page ${state.newsPage} of ${maxPages || 1}`;
        prevBtn.disabled = state.newsPage <= 1;
        nextBtn.disabled = state.newsPage >= maxPages;
    }

    /**
     * Helpers
     */
    function showError(msg) {
        errorBar.textContent = msg;
        errorBar.style.display = 'block';
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function hideError() {
        errorBar.style.display = 'none';
    }

    /**
     * Listeners
     */
    searchBtn.addEventListener('click', () => {
        const val = searchInput.value.trim().toUpperCase();
        if (!val) return;

        // If it looks like a symbol (1-5 chars), fetch market data
        if (val.length <= 10) {
            fetchMarketData(val);
        }
        
        // Also update news query
        state.query = val;
        state.newsPage = 1;
        currentFilterTxt.textContent = `Analysis for: ${val}`;
        fetchNews();
    });

    searchInput.addEventListener('keypress', (e) => { if (e.key === 'Enter') searchBtn.click(); });

    navButtons.forEach(btn => {
        btn.addEventListener('click', () => {
            navButtons.forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            state.query = btn.getAttribute('data-q');
            state.newsPage = 1;
            currentFilterTxt.textContent = btn.querySelector('.nav-label').textContent;
            fetchNews();
        });
    });

    prevBtn.addEventListener('click', () => { if (state.newsPage > 1) { state.newsPage--; fetchNews(); } });
    nextBtn.addEventListener('click', () => { state.newsPage++; fetchNews(); });

    // Start
    init();
});

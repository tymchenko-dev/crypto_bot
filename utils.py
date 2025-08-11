import aiohttp
import asyncio
import time
import re
import logging
from typing import Optional, List, Dict, Tuple, Any
import requests
import matplotlib.pyplot as plt
import io
import datetime

from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from config import (
    BOT_TOKEN,
    CRYPTO_NEWS_API_KEY,
    ALPHA_VANTAGE_API_KEY,
    COINGECKO_API_URL,
    SUPPORTED_FIAT_CURRENCIES,
    SUPPORTED_CURRENCIES,
    CRYPTO_TICKER_TO_ID,
    TOP_10_STOCKS,
)

logger = logging.getLogger(__name__)

# --- Command parsing functions ---

def parse_convert_command(text: str) -> Optional[Tuple[str, str, str]]:
    """Parse a convert command from text."""
    pattern = r"convert\s+(\d*\.?\d+)\s+([A-Za-z]+)\s+to\s+([A-Za-z]+)"
    match = re.match(pattern, text.strip(), re.IGNORECASE)
    if not match:
        return None
    amount, from_cur, to_cur = match.groups()
    return amount, from_cur.upper(), to_cur.upper()

def parse_conversion_message(text: str) -> Optional[Tuple[float, str, str]]:
    """Parse a conversion message from text."""
    text = text.lower().strip()
    if not text.startswith("convert "):
        return None
    try:
        _, amount, from_cur, _, to_cur = text.split()
        return float(amount), from_cur.lower(), to_cur.lower()
    except Exception as e:
        logger.error(f"parse_conversion_message error: {e}")
        return None

# --- Main menu keyboard ---

def get_main_menu_keyboard(lang_code: str) -> InlineKeyboardMarkup:
    """Return the main menu keyboard."""
    buttons = [
        InlineKeyboardButton(text="📈 Stocks", callback_data="menu_stocks"),
        InlineKeyboardButton(text="💰 Crypto", callback_data="menu_crypto"),
        InlineKeyboardButton(text="🔄 Convert", callback_data="menu_convert"),
        InlineKeyboardButton(text="📰 News", callback_data="menu_news"),
    ]
    return InlineKeyboardMarkup(inline_keyboard=[buttons])

# --- Global aiohttp sessions ---

crypto_session: Optional[aiohttp.ClientSession] = None
stocks_session: Optional[aiohttp.ClientSession] = None

# --- Caching ---

price_cache: Dict[str, Tuple[float, float]] = {}          # {coin_id: (price, timestamp)}
stocks_price_cache: Dict[str, Tuple[float, float]] = {}   # {ticker: (price, timestamp)}

_coin_cache: Optional[List[Dict[str, Any]]] = None
_coin_cache_time: float = 0
coin_lookup_table: Dict[str, str] = {}

# --- Session management ---

async def init_crypto_session():
    global crypto_session
    if crypto_session is None or crypto_session.closed:
        crypto_session = aiohttp.ClientSession()

async def close_crypto_session():
    global crypto_session
    if crypto_session and not crypto_session.closed:
        await crypto_session.close()

async def init_stocks_session():
    global stocks_session
    if stocks_session is None or stocks_session.closed:
        stocks_session = aiohttp.ClientSession()

async def close_stocks_session():
    global stocks_session
    if stocks_session and not stocks_session.closed:
        await stocks_session.close()

async def init_session():
    """Initialize all aiohttp sessions."""
    await init_crypto_session()
    await init_stocks_session()

async def close_session():
    """Close all aiohttp sessions."""
    await close_crypto_session()
    await close_stocks_session()

# --- Crypto functions ---

async def fetch_coins(force: bool = False) -> Dict[str, str]:
    """
    Fetch the list of coins from CoinGecko and build a lookup table.
    """
    global _coin_cache, _coin_cache_time, coin_lookup_table

    await init_crypto_session()
    now = time.time()

    if not force and _coin_cache and (now - _coin_cache_time) < 600:
        return {coin["id"]: coin["id"] for coin in _coin_cache}

    url = "https://api.coingecko.com/api/v3/coins/list"
    try:
        async with crypto_session.get(url) as response:
            if response.status == 429:
                logger.warning("CoinGecko API rate limit exceeded.")
                raise Exception("429 Too Many Requests — API limit exceeded.")
            response.raise_for_status()
            data = await response.json()
    except Exception as e:
        logger.error(f"fetch_coins error: {e}")
        return {}

    _coin_cache = data
    _coin_cache_time = now
    coin_lookup_table.clear()

    for coin in data:
        coin_id = coin["id"]
        name = coin["name"].lower()
        symbol = coin["symbol"].lower()
        coin_lookup_table[coin_id] = coin_id
        coin_lookup_table[name] = coin_id
        coin_lookup_table[symbol] = coin_id
        coin_lookup_table[name.replace(" ", "")] = coin_id
        coin_lookup_table[symbol.upper()] = coin_id
        coin_lookup_table[coin_id.lower()] = coin_id

    return {coin["id"]: coin["id"] for coin in data}

async def get_price(coin_id: str, vs_currency: str) -> Optional[float]:
    """
    Get the price of a coin in a given currency.
    """
    await init_crypto_session()
    now = time.time()

    if coin_id in price_cache:
        price, timestamp = price_cache[coin_id]
        if now - timestamp < 60:
            return price

    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_id}&vs_currencies={vs_currency}"
    for attempt in range(3):
        try:
            async with crypto_session.get(url) as response:
                if response.status == 429:
                    logger.warning("CoinGecko API rate limit exceeded. Retrying...")
                    await asyncio.sleep(5)
                    continue
                response.raise_for_status()
                data = await response.json()
                price = data.get(coin_id, {}).get(vs_currency)
                if price is not None:
                    price_cache[coin_id] = (price, now)
                return price
        except Exception as e:
            logger.error(f"get_price error (attempt {attempt+1}): {e}")
            await asyncio.sleep(1)
    return None

async def get_market_chart(coin_id: str, vs_currency: str, days: int) -> List[float]:
    """
    Get market chart data for a coin.
    """
    await init_crypto_session()
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
    params = {"vs_currency": vs_currency, "days": days}

    for attempt in range(3):
        try:
            async with crypto_session.get(url, params=params) as response:
                if response.status == 429:
                    logger.warning("CoinGecko API rate limit exceeded. Retrying...")
                    await asyncio.sleep(5)
                    continue
                response.raise_for_status()
                data = await response.json()
                prices = data.get("prices", [])
                return [price[1] for price in prices]
        except Exception as e:
            logger.error(f"get_market_chart error (attempt {attempt+1}): {e}")
            await asyncio.sleep(1)
    return []

async def resolve_coin_id(name: str) -> Optional[str]:
    """
    Resolve a coin name, symbol, or id to a CoinGecko coin id.
    """
    await init_crypto_session()
    name = name.lower()

    # 1. Explicit mapping from config
    if name in CRYPTO_TICKER_TO_ID:
        return CRYPTO_TICKER_TO_ID[name]
    if name.upper() in CRYPTO_TICKER_TO_ID:
        return CRYPTO_TICKER_TO_ID[name.upper()]

    # 2. CoinGecko search API
    try:
        async with crypto_session.get("https://api.coingecko.com/api/v3/search", params={"query": name}) as resp:
            if resp.status != 200:
                logger.warning("CoinGecko search API error.")
                return None
            data = await resp.json()
            for coin in data.get("coins", []):
                if (
                    coin["id"].lower() == name or
                    coin["symbol"].lower() == name or
                    coin["name"].lower() == name
                ):
                    return coin["id"]
    except Exception as e:
        logger.error(f"resolve_coin_id search error: {e}")

    # 3. Lookup table
    if not coin_lookup_table:
        await fetch_coins()
    normalized = re.sub(r"[^a-zA-Z0-9]", "", name).lower()
    coin_id = coin_lookup_table.get(normalized)
    if coin_id:
        return coin_id
    for key in coin_lookup_table:
        if normalized in key:
            return coin_lookup_table[key]
    return None

# --- Crypto price history and plotting ---

async def fetch_crypto_history(coin_id: str, days: int = 30) -> List[Tuple[datetime.datetime, float]]:
    """
    Fetch historical price data for a coin.
    """
    await init_crypto_session()
    url = f"https://api.coingecko.com/api/v3/coins/{coin_id}/market_chart"
    params = {"vs_currency": "usd", "days": days}
    try:
        async with crypto_session.get(url, params=params) as resp:
            data = await resp.json()
            prices = data.get("prices", [])
            return [(datetime.datetime.fromtimestamp(ts/1000), price) for ts, price in prices]
    except Exception as e:
        logger.error(f"fetch_crypto_history error: {e}")
        return []

def plot_price_history(prices: List[Tuple[datetime.datetime, float]], coin_name: str) -> io.BytesIO:
    """
    Plot price history and return as BytesIO buffer.
    """
    if not prices:
        raise ValueError("No price data to plot.")
    dates, values = zip(*prices)
    plt.figure(figsize=(6, 3))
    plt.plot(dates, values, label=coin_name)
    plt.title(f"{coin_name} price history")
    plt.xlabel("Date")
    plt.ylabel("USD")
    plt.grid(True)
    plt.tight_layout()
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    plt.close()
    buf.seek(0)
    return buf

# --- Stock functions ---

async def get_stock_price(ticker: str) -> Optional[float]:
    """
    Get the current price for a stock ticker.
    """
    await init_stocks_session()
    now = time.time()

    if ticker in stocks_price_cache:
        price, ts = stocks_price_cache[ticker]
        if now - ts < 60:
            return price

    url = "https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": ticker,
        "apikey": ALPHA_VANTAGE_API_KEY,
    }
    try:
        async with stocks_session.get(url, params=params) as resp:
            if resp.status != 200:
                logger.warning(f"Alpha Vantage API error for {ticker}: {resp.status}")
                return None
            data = await resp.json()
            quote = data.get("Global Quote", {})
            price_str = quote.get("05. price")
            if price_str:
                price = float(price_str)
                stocks_price_cache[ticker] = (price, now)
                return price
    except Exception as e:
        logger.error(f"get_stock_price error: {e}")
    return None

async def get_top_10_stocks_prices() -> Dict[str, Optional[float]]:
    """
    Get prices for the top 10 stocks.
    """
    prices = {}
    for ticker in TOP_10_STOCKS:
        price = await get_stock_price(ticker)
        prices[ticker] = price
        await asyncio.sleep(12)  # Alpha Vantage rate limit
    return prices

# --- Currency conversion functions ---

def ticker_to_id(ticker: str) -> Optional[str]:
    """Convert a ticker to a CoinGecko id or fiat code."""
    ticker = ticker.lower()
    if ticker in CRYPTO_TICKER_TO_ID:
        return CRYPTO_TICKER_TO_ID[ticker]
    if ticker in SUPPORTED_FIAT_CURRENCIES:
        return ticker
    return None

def get_conversion_rate(from_currency: str, to_currency: str) -> Optional[float]:
    """Get conversion rate between two currencies."""
    from_id = ticker_to_id(from_currency)
    to_id = ticker_to_id(to_currency)
    if not from_id or not to_id:
        return None

    try:
        if from_id in SUPPORTED_FIAT_CURRENCIES:
            params = {
                "ids": to_id if to_id not in SUPPORTED_FIAT_CURRENCIES else "",
                "vs_currencies": from_id
            }
            r = requests.get(COINGECKO_API_URL, params=params, timeout=10)
            if r.status_code != 200:
                return None
            data = r.json()
            if to_id in data and from_id in data[to_id] and data[to_id][from_id] != 0:
                return 1 / data[to_id][from_id]
            return None

        params = {
            "ids": from_id,
            "vs_currencies": to_id
        }
        r = requests.get(COINGECKO_API_URL, params=params, timeout=10)
        if r.status_code != 200:
            return None
        data = r.json()
        if from_id in data and to_id in data[from_id]:
            return data[from_id][to_id]
    except Exception as e:
        logger.error(f"get_conversion_rate error: {e}")
    return None

def convert(amount: float, from_currency: str, to_currency: str) -> Optional[float]:
    """Convert amount from one currency to another."""
    rate = get_conversion_rate(from_currency, to_currency)
    if rate is None:
        return None
    return amount * rate

async def convert_async(amount: float, from_cur: str, to_cur: str) -> Optional[float]:
    """
    Asynchronous currency conversion using CoinGecko and coin id resolution.
    """
    from_cur = from_cur.lower()
    to_cur = to_cur.lower()

    await init_crypto_session()

    # Both fiat
    if from_cur in SUPPORTED_FIAT_CURRENCIES and to_cur in SUPPORTED_FIAT_CURRENCIES:
        url = f"https://api.coingecko.com/api/v3/simple/price?ids=tether&vs_currencies={from_cur},{to_cur}"
        try:
            async with crypto_session.get(url) as resp:
                data = await resp.json()
                tether_to_from = data.get("tether", {}).get(from_cur)
                tether_to_to = data.get("tether", {}).get(to_cur)
                if tether_to_from and tether_to_to:
                    usd_amount = amount / tether_to_from
                    return usd_amount * tether_to_to
        except Exception as e:
            logger.error(f"convert_async fiat error: {e}")
        return None

    # One fiat, one coin
    from_id = await resolve_coin_id(from_cur)
    to_id = await resolve_coin_id(to_cur)
    if from_id is None and from_cur in SUPPORTED_FIAT_CURRENCIES:
        from_id = from_cur
    if to_id is None and to_cur in SUPPORTED_FIAT_CURRENCIES:
        to_id = to_cur

    if from_id is None or to_id is None:
        return None

    try:
        from_price = (
            await get_price(from_id, "usd")
            if from_id not in SUPPORTED_FIAT_CURRENCIES
            else 1.0 if from_id == "usd"
            else await get_price("tether", from_id)
        )
        to_price = (
            await get_price(to_id, "usd")
            if to_id not in SUPPORTED_FIAT_CURRENCIES
            else 1.0 if to_id == "usd"
            else await get_price("tether", to_id)
        )
        if from_price is None or to_price is None:
            return None
        return (amount * from_price) / to_price
    except Exception as e:
        logger.error(f"convert_async error: {e}")
        return None

# --- Crypto news functions ---

async def get_crypto_news(currency: Optional[str] = None, regions: Optional[str] = None, kind: Optional[str] = None) -> List[Dict[str, Any]]:
    """
    Get crypto news from CryptoPanic API.
    """
    if not CRYPTO_NEWS_API_KEY:
        raise ValueError("CryptoPanic API key is not set in config.")

    url = "https://cryptopanic.com/api/v1/posts/"
    params = {
        "auth_token": CRYPTO_NEWS_API_KEY,
        "filter": "hot",
    }
    if currency:
        params["currencies"] = currency.upper()
    if regions:
        params["regions"] = regions
    if kind:
        params["kind"] = kind

    await init_crypto_session()
    try:
        async with crypto_session.get(url, params=params) as response:
            if response.status == 429:
                logger.warning("CryptoPanic API rate limit exceeded.")
                raise Exception("CryptoPanic API limit exceeded (429 Too Many Requests).")
            if response.status != 200:
                raise Exception(f"CryptoPanic API error: HTTP {response.status}")
            data = await response.json()
    except Exception as e:
        logger.error(f"get_crypto_news error: {e}")
        return []

    results = []
    for post in data.get("results", []):
        title = post.get("title")
        published_at = post.get("published_at")
        url = post.get("url")
        results.append({
            "title": title,
            "published_at": published_at,
            "url": url
        })
    return results

from datetime import datetime, timezone

# Пример для fetch_crypto_news
async def fetch_crypto_news() -> List[Dict[str, Any]]:
    import logging
    logger = logging.getLogger(__name__)
    from datetime import datetime, timezone
    if not CRYPTO_NEWS_API_KEY:
        logger.error("CryptoPanic API key is not set in config.")
        return []
    url = f"https://cryptopanic.com/api/v1/posts/?auth_token={CRYPTO_NEWS_API_KEY}"
    await init_crypto_session()
    try:
        async with crypto_session.get(url) as resp:
            if resp.status != 200:
                logger.error(f"CryptoPanic API error: {resp.status}")
                return []
            data = await resp.json()
            results = data.get('results', [])
            logger.info(f"Fetched {len(results)} news items from CryptoPanic")
            today = datetime.now(timezone.utc).date()
            todays = []
            others = []
            for post in results:
                published = post.get('published_at')
                if published:
                    try:
                        dt = datetime.fromisoformat(published.replace('Z', '+00:00'))
                        if dt.date() == today:
                            todays.append(post)
                        else:
                            others.append(post)
                    except Exception:
                        others.append(post)
            news = todays + others
            return news[:10]
    except Exception as e:
        logger.error(f"fetch_crypto_news error: {e}")
        return []
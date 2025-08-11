"""
Configuration file for the crypto bot.
Loads environment variables and defines supported currencies and mappings.
"""

import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CRYPTO_NEWS_API_KEY = os.getenv("CRYPTO_NEWS_API_KEY")
ALPHA_VANTAGE_API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in environment variables")
if not CRYPTO_NEWS_API_KEY:
    raise ValueError("CRYPTO_NEWS_API_KEY is not set in environment variables")
if not ALPHA_VANTAGE_API_KEY:
    raise ValueError("ALPHA_VANTAGE_API_KEY is not set in environment variables")

# CoinGecko API URL for getting cryptocurrency rates
COINGECKO_API_URL = "https://api.coingecko.com/api/v3/simple/price"

# Main fiat currencies for conversion (lowercase as required by CoinGecko)
SUPPORTED_FIAT_CURRENCIES = ["usd", "eur", "uah", "rub", "chf"]

# Supported currencies — combined list (fiat + crypto)
SUPPORTED_CURRENCIES = ["usd", "eur", "uah", "chf", "rub", "btc", "eth", "usdt"]

# Mapping of crypto tickers to CoinGecko IDs (for rate requests)
CRYPTO_TICKER_TO_ID = {
    "btc": "bitcoin",
    "eth": "ethereum",
    "usdt": "tether",
    # Extend as needed:
    # "bnb": "binancecoin",
    # "ada": "cardano",
}

# Top 10 popular stocks for example
TOP_10_STOCKS = [
    "AAPL", "MSFT", "AMZN", "GOOGL", "FB",
    "TSLA", "BRK.B", "JNJ", "V",
]
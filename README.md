# 🤖 Crypto & Stocks Telegram Bot

A modern, multi-language Telegram bot for real-time cryptocurrency and stock tracking, conversion, and alerts — all inside Telegram.

> 🛠️ **My first Telegram bot project**  
> ⏱️ Built in just **3 days** to explore async Python, real APIs, and bot architecture.

👉 [Try the bot on Telegram](https://t.me/cryptotrack_master_bot)

---

## 💡 Project Overview

This bot helps users:

- Track **real-time prices** for cryptocurrencies and stocks
- Get **crypto news headlines**
- Convert between **crypto and fiat currencies**
- Manage **favorites** and **price alerts**
- Interact in **six languages**

This was my **first practical Telegram bot**, created to apply:
- Asynchronous programming in Python
- Integration with third-party APIs
- Modular design and environment-based configuration

---

## ✨ Features

- 📈 **Crypto prices** (CoinGecko API)
- 💹 **Stock prices** (Alpha Vantage API)
- 📰 **Crypto news** (CryptoPanic API)
- ⭐️ **Favorites list**
- 🔔 **Price alerts**
- 🔄 **Currency conversion** (crypto ↔ fiat / crypto ↔ crypto)
- 🕓 **User history** (queries and alerts)
- 🌍 **Multi-language UI** (English, French, German, Italian, Russian, Ukrainian)
- ⚡ **Fully asynchronous** (using `aiogram` + `aiohttp`)

---

## 🛠️ Tech Stack

- **Python 3.9**
- [Aiogram](https://docs.aiogram.dev/)
- [aiohttp](https://docs.aiohttp.org/)
- [SQLite](https://www.sqlite.org/)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
- [matplotlib](https://matplotlib.org/) *(optional: for charts)*

---

## 🚀 Getting Started

1. **Clone**
   ```bash
   git clone https://github.com/yourusername/crypto-bot.git
   cd crypto-bot
   ```
2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
3. **Set up environment variables**  
   Create a `.env` file in the root:
   ```
   BOT_TOKEN=your_telegram_bot_token
   CRYPTO_NEWS_API_KEY=your_cryptopanic_api_key
   ALPHA_VANTAGE_API_KEY=your_alpha_vantage_api_key
   ```
4. **Run the bot**
   ```bash
   python bot.py
   ```

---

## 📸 Screenshots

1. **Bot profile and username**  
   ![Bot profile](img/1.png)

2. **Welcome message and stocks menu**  
   ![Welcome and stocks](img/2.png)

3. **Crypto menu and price display**  
   ![Crypto menu](img/3.png)

4. **Crypto news feed**  
   ![Crypto news](img/4.png)

5. **Currency conversion examples**  
   ![Conversion](img/5.png)

6. **Price alerts and notifications**  
   ![Alerts](img/6.png)

---

## 📄 License

This project is licensed under the MIT License.

---

## 🙋 Author

**Vladyslav Tymchenko**  
Python Beginner | Telegram Bot Developer  
🛠️ First bot project built in 3 days  
📫 [LinkedIn](https://www.linkedin.com/in/vladyslav-tymchenko-6686bb311/)
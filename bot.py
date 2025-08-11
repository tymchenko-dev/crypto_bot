import asyncio
import random
from collections import deque
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery, BotCommand
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

from config import BOT_TOKEN
from utils import (
    fetch_coins,
    get_price,
    init_session,
    close_session,
    resolve_coin_id,
    get_stock_price,
    TOP_10_STOCKS,
    fetch_crypto_news,
    convert_async
)
from translations import LANGUAGES, MESSAGES, COMMANDS

from user_profiles import (
    init_db,
    add_history,
    add_favorite,
    remove_favorite,
    get_profile,
    add_alert,
    get_alerts,
    remove_alert,
    save_profile
)
from datetime import datetime

# === ИНИЦИАЛИЗАЦИЯ БАЗЫ ===
init_db()

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher(storage=MemoryStorage())

POPULAR_COINS = ["bitcoin", "ethereum", "ripple", "cardano", "dogecoin"]

COIN_META = {
    "bitcoin": {"symbol": "₿", "ticker": "BTC"},
    "ethereum": {"symbol": "Ξ", "ticker": "ETH"},
    "ripple": {"symbol": "✕", "ticker": "XRP"},
    "cardano": {"symbol": "₳", "ticker": "ADA"},
    "dogecoin": {"symbol": "Ð", "ticker": "DOGE"},
    "solana": {"symbol": "◎", "ticker": "SOL"},
    "tron": {"symbol": "ⓣ", "ticker": "TRX"},
}

LANG_FLAGS = {"en": "🇬🇧", "fr": "🇫🇷", "de": "🇩🇪", "it": "🇮🇹", "ru": "🇷🇺", "uk": "🇺🇦"}

# === ФУНКЦИЯ РЕГИСТРАЦИИ КОМАНД ДЛЯ ПОДСКАЗОК ===

async def set_bot_commands():
    """Устанавливает команды для Telegram-бота."""
    commands = [
        BotCommand(command="start", description="Start the bot"),
        BotCommand(command="change_language", description="Change language"),
        BotCommand(command="favorites", description="Show favorites"),
        BotCommand(command="add_favorite", description="Add coin to favorites"),
        BotCommand(command="remove_favorite", description="Remove coin from favorites"),
        BotCommand(command="history", description="Show your query history"),
        BotCommand(command="alert", description="Set price alert"),
        BotCommand(command="alerts", description="Show your alerts"),
        BotCommand(command="remove_alert", description="Remove price alert"),
    ]
    await bot.set_my_commands(commands)

# === ФУНКЦИЯ АВТОУДАЛЕНИЯ СТАРЫХ СООБЩЕНИЙ О КОИНАХ ===

async def track_and_cleanup_messages(sent_msg: types.Message, state: FSMContext):
    """Удаляет старые сообщения о монетах, чтобы не засорять чат."""
    if not sent_msg.text or not sent_msg.text.startswith("💰"):
        return

    data = await state.get_data()
    history = data.get("coin_messages", deque(maxlen=10))

    if len(history) == 10:
        old_id = history.popleft()
        try:
            await bot.delete_message(sent_msg.chat.id, old_id)
        except Exception as e:
            print(f"Error deleting message: {e}")

    history.append(sent_msg.message_id)
    await state.update_data(coin_messages=history)

# === МЕТОДЫ ===

def t(key: str, lang: str, **kwargs) -> str:
    """Возвращает перевод строки по ключу и языку."""
    txt = MESSAGES.get(key, {}).get(lang) or MESSAGES.get(key, {}).get("en", "")
    return txt.format(**kwargs) if kwargs else txt

def get_language_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура выбора языка."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=f"{LANG_FLAGS[c]} {n}", callback_data=f"lang_{c}")]
        for c, n in LANGUAGES.items()
    ])

def get_crypto_keyboard(lang: str) -> InlineKeyboardMarkup:
    """Клавиатура популярных криптовалют."""
    buttons = [InlineKeyboardButton(text=coin.title(), callback_data=f"coin_{coin}") for coin in POPULAR_COINS]
    rows = [buttons[i:i+2] for i in range(0, len(buttons), 2)]
    return InlineKeyboardMarkup(inline_keyboard=rows)

def get_stocks_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура топ-10 акций."""
    buttons = [InlineKeyboardButton(text=ticker, callback_data=f"stock_{ticker}") for ticker in TOP_10_STOCKS]
    return InlineKeyboardMarkup(inline_keyboard=[buttons[i:i+3] for i in range(0, len(buttons), 3)])

def get_main_menu_keyboard(lang_code: str) -> InlineKeyboardMarkup:
    """Главное меню (можно вынести в отдельный модуль при росте проекта)."""
    buttons = [
        InlineKeyboardButton(text="📈 Stocks", callback_data="menu_stocks"),
        InlineKeyboardButton(text="💰 Crypto", callback_data="menu_crypto"),
        InlineKeyboardButton(text="🔄 Convert", callback_data="menu_convert"),
        InlineKeyboardButton(text="📰 News", callback_data="menu_news"),
    ]
    return InlineKeyboardMarkup(inline_keyboard=[[btn] for btn in buttons])

def get_user_language(user_id: int) -> str:
    """Определяет язык пользователя по профилю."""
    profile = get_profile(user_id)
    return profile["preferences"].get("lang", "en")

# === КОМАНДЫ ===

@dp.message(lambda m: m.text and m.text.lower() in [
    "/change_language",
    "/changer_la_langue",
    "/sprache_ändern",
    "/cambia_lingua",
    "/сменить_язык",
    "/змінити_мову"
])
async def cmd_change_language_aliases(msg: types.Message, state: FSMContext):
    """Обработчик смены языка через разные команды."""
    lang = get_user_language(msg.from_user.id)
    await msg.answer(
        t("language_prompt", lang),
        reply_markup=get_language_keyboard()
    )

@dp.message(Command("start"))
async def cmd_start(msg: types.Message, state: FSMContext):
    """Стартовое сообщение."""
    lang = get_user_language(msg.from_user.id)
    await msg.answer(t("welcome", lang), reply_markup=get_main_menu_keyboard(lang))

@dp.message(Command("favorites"))
async def cmd_favorites(msg: types.Message):
    """Показывает избранные монеты пользователя."""
    profile = get_profile(msg.from_user.id)
    favs = profile["favorites"]
    if not favs:
        await msg.answer(t("no_favorites", get_user_language(msg.from_user.id)))
        return

    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=coin, callback_data=f"favprice_{coin}")]
            for coin in favs
        ]
    )
    await msg.answer(t("your_favorites", get_user_language(msg.from_user.id)), reply_markup=keyboard)

@dp.message(Command("add_favorite"))
async def cmd_add_favorite(msg: types.Message):
    """Добавляет монету в избранное."""
    lang = get_user_language(msg.from_user.id)
    parts = msg.text.strip().split()
    if len(parts) != 2:
        await msg.answer(t("usage_add_favorite", lang))
        return
    coin = parts[1].upper()
    add_favorite(msg.from_user.id, coin)
    await msg.answer(t("added_to_favorites", lang, coin=coin))

@dp.message(Command("remove_favorite"))
async def cmd_remove_favorite(msg: types.Message):
    """Удаляет монету из избранного."""
    lang = get_user_language(msg.from_user.id)
    parts = msg.text.strip().split()
    if len(parts) != 2:
        await msg.answer(t("usage_remove_favorite", lang))
        return
    coin = parts[1].upper()
    remove_favorite(msg.from_user.id, coin)
    await msg.answer(t("removed_from_favorites", lang, coin=coin))

@dp.message(Command("history"))
async def cmd_history(msg: types.Message):
    """Показывает историю запросов пользователя."""
    profile = get_profile(msg.from_user.id)
    history = profile["history"][-10:]
    lang = get_user_language(msg.from_user.id)
    if not history:
        await msg.answer(t("no_history", lang))
        return
    text = t("your_history", lang) + "\n"
    for h in history:
        text += f"{h.get('timestamp', '')}: {h.get('query', '')}\n"
    await msg.answer(text)

@dp.message(Command("alert"))
async def cmd_alert(msg: types.Message):
    """Устанавливает алерт на цену."""
    lang = get_user_language(msg.from_user.id)
    parts = msg.text.strip().split()
    if len(parts) not in (3, 4):
        await msg.answer(t("usage_alert", lang))
        return
    coin, price = parts[1], parts[2]
    direction = parts[3].lower() if len(parts) == 4 else "above"
    if direction not in ("above", "below"):
        await msg.answer(t("alert_direction_error", lang))
        return
    try:
        price = float(price)
    except ValueError:
        await msg.answer(t("invalid_price", lang))
        return
    add_alert(msg.from_user.id, coin, price, direction)
    await msg.answer(t("alert_set", lang, coin=coin.upper(), price=price, direction=direction))

@dp.message(Command("alerts"))
async def cmd_alerts(msg: types.Message):
    """Показывает все алерты пользователя."""
    alerts = get_alerts(msg.from_user.id)
    lang = get_user_language(msg.from_user.id)
    if not alerts:
        await msg.answer(t("no_alerts", lang))
        return
    text = t("your_alerts", lang) + "\n"
    for a in alerts:
        text += f"{a['coin']}: ${a['target']}\n"
    await msg.answer(text)

@dp.message(Command("remove_alert"))
async def cmd_remove_alert(msg: types.Message):
    """Удаляет алерт."""
    lang = get_user_language(msg.from_user.id)
    parts = msg.text.strip().split()
    if len(parts) != 2:
        await msg.answer(t("usage_remove_alert", lang))
        return
    coin = parts[1]
    remove_alert(msg.from_user.id, coin)
    await msg.answer(t("alert_removed", lang, coin=coin.upper()))

# === НОВОСТИ ===

@dp.callback_query(F.data == "menu_news")
async def on_menu_news(cb: CallbackQuery, state: FSMContext):
    """Показывает новости по криптовалютам."""
    lang = get_user_language(cb.from_user.id)
    try:
        articles = await fetch_crypto_news()
    except Exception as e:
        print(f"NEWS API ERROR: {e}")
        await cb.message.answer(t("timeout_error", lang))
        await cb.answer()
        return

    if not articles or not isinstance(articles, list):
        await cb.message.answer(t("no_news_found", lang))
        await cb.answer()
        return

    await cb.message.answer(t("crypto_news", lang))
    for art in articles[:10]:
        if isinstance(art, dict):
            published_at = art.get('published_at', 'N/A')
            title = art.get('title', 'No title')
            url = art.get('url') or art.get('link') or ''
            msg = f"{published_at}: {title}"
            if url:
                msg += f"\n{url}"
        else:
            msg = str(art)
        if msg.strip():
            await cb.message.answer(msg)
    await cb.answer()

# === КРИПТОВАЛЮТА ===

@dp.callback_query(F.data == "menu_crypto")
async def on_menu_crypto(cb: CallbackQuery, state: FSMContext):
    """Показывает меню выбора криптовалюты."""
    lang = get_user_language(cb.from_user.id)
    await cb.message.answer(t("select_crypto", lang), reply_markup=get_crypto_keyboard(lang))
    await cb.answer()

@dp.callback_query(F.data.startswith("coin_"))
async def on_coin_selected(cb: CallbackQuery, state: FSMContext):
    """Показывает цену выбранной криптовалюты."""
    lang = get_user_language(cb.from_user.id)
    coin = cb.data[len("coin_"):]
    try:
        coin_id = await resolve_coin_id(coin)
        price = await get_price(coin_id, vs_currency="usd")
    except Exception as e:
        print(f"COIN API ERROR: {e}")
        await cb.message.answer(t("timeout_error", lang))
        await cb.answer()
        return
    if price is None:
        await cb.message.answer(t("price_not_found", lang, symbol=coin.upper()))
    else:
        meta = COIN_META.get(coin_id, {})
        emoji = meta.get("symbol", "")
        ticker = meta.get("ticker", coin.upper())
        name = coin_id.capitalize() if coin_id else coin.capitalize()
        trend_chart = "▁▂█▁▁▃▂▁▅▆"
        sent = await cb.message.answer(
            f"💰 {name} {emoji} ({ticker})\n"
            f"Current price: ${price:.2f} USD 📊\n"
            f"Trend: {trend_chart}"
        )
        await track_and_cleanup_messages(sent, state)
    await cb.answer()

# === АКЦИИ ===

@dp.callback_query(F.data == "menu_stocks")
async def on_menu_stocks(cb: CallbackQuery, state: FSMContext):
    """Показывает меню выбора акций."""
    await cb.message.answer("Select a stock:", reply_markup=get_stocks_keyboard())
    await cb.answer()

@dp.callback_query(F.data.startswith("stock_"))
async def on_stock_selected(cb: CallbackQuery, state: FSMContext):
    """Показывает цену выбранной акции."""
    lang = get_user_language(cb.from_user.id)
    ticker = cb.data[len("stock_"):]
    try:
        price = await get_stock_price(ticker)
    except Exception as e:
        print(f"STOCK API ERROR: {e}")
        await cb.message.answer(t("timeout_error", lang))
        await cb.answer()
        return
    if price is None:
        await cb.message.answer(t("price_not_found", lang, symbol=ticker))
    else:
        blocks = '▁▂▃▄▅▆▇█'
        trend = ''.join(random.choice(blocks) for _ in range(10))
        await cb.message.answer(
            f"📈 {ticker}\n"
            f"Current price: ${price:.2f} USD 📊\n"
            f"Trend: {trend}"
        )
    await cb.answer()

@dp.callback_query(F.data.startswith("favprice_"))
async def on_favorite_price(cb: CallbackQuery, state: FSMContext):
    """Показывает цену избранной монеты или акции."""
    lang = get_user_language(cb.from_user.id)
    coin = cb.data[len("favprice_"):]
    if coin.upper() in TOP_10_STOCKS:
        try:
            price = await get_stock_price(coin.upper())
        except Exception as e:
            print(f"FAV STOCK API ERROR: {e}")
            await cb.message.answer(t("timeout_error", lang))
            await cb.answer()
            return
        if price is not None:
            blocks = '▁▂▃▄▅▆▇█'
            trend = ''.join(random.choice(blocks) for _ in range(10))
            await cb.message.answer(
                f"📈 {coin.upper()}\n"
                f"Current price: ${price:.2f} USD 📊\n"
                f"Trend: {trend}"
            )
            await cb.answer()
            return
    try:
        coin_id = await resolve_coin_id(coin)
        if coin_id:
            price = await get_price(coin_id, vs_currency="usd")
        else:
            price = None
    except Exception as e:
        print(f"FAV COIN API ERROR: {e}")
        await cb.message.answer(t("timeout_error", lang))
        await cb.answer()
        return
    meta = COIN_META.get(coin_id, {})
    emoji = meta.get("symbol", "")
    ticker = meta.get("ticker", coin.upper())
    name = coin_id.capitalize() if coin_id else coin.capitalize()
    trend_chart = "▁▂█▁▁▃▂▁▅▆"
    if price is not None:
        await cb.message.answer(
            f"💰 {name} {emoji} ({ticker})\n"
            f"Current price: ${price:.2f} USD 📊\n"
            f"Trend: {trend_chart}"
        )
    else:
        await cb.message.answer(t("price_not_found", lang, symbol=coin))
    await cb.answer()

# === КОНВЕРТАЦИЯ ===

@dp.callback_query(F.data == "menu_convert")
async def on_menu_convert(cb: CallbackQuery, state: FSMContext):
    """Показывает меню конвертации валют."""
    lang = get_user_language(cb.from_user.id)
    await cb.message.answer(
        t("convert_prompt", lang)
    )
    await cb.answer()

# === ОБРАБОТЧИК ВЫБОРА ЯЗЫКА ===

@dp.callback_query(F.data.startswith("lang_"))
async def on_language_selected(cb: CallbackQuery, state: FSMContext):
    """Обработчик выбора языка."""
    lang_code = cb.data[len("lang_"):]
    profile = get_profile(cb.from_user.id)
    profile["preferences"]["lang"] = lang_code
    save_profile(profile)
    await cb.message.edit_text(
        t("welcome", lang_code),
        reply_markup=get_main_menu_keyboard(lang_code)
    )
    await cb.answer("Language changed!")

# === КЛЮЧЕВЫЕ СЛОВА НОВОСТЕЙ ===

@dp.message(lambda m: m.text and m.text.lower() in COMMANDS.get("news", {}).values())
async def keyword_news(m: types.Message):
    """Показывает новости по ключевому слову."""
    lang = get_user_language(m.from_user.id)
    try:
        articles = await fetch_crypto_news()
    except Exception as e:
        print(f"NEWS API ERROR: {e}")
        await m.reply(t("timeout_error", lang))
        return

    if not articles or not isinstance(articles, list):
        await m.reply(t("no_news_found", lang))
        return

    await m.reply(t("crypto_news", lang))
    for art in articles[:5]:
        if isinstance(art, dict):
            published_at = art.get('published_at', 'N/A')
            title = art.get('title', 'No title')
            url = art.get('url', '')
            msg = f"{published_at}: <a href='{url}'>{title}</a>"
        else:
            msg = str(art)
        if msg.strip():
            await m.reply(msg, parse_mode="HTML")

# === ТЕКСТОВЫЕ КОМАНДЫ: news, convert, тикеры и акции ===

async def handle_convert_command(m, lang, parts):
    """Обработка команды конвертации."""
    _, amount_str, from_curr, _, to_curr = parts
    try:
        amount = float(amount_str.replace(",", "."))
        result = await convert_async(amount, from_curr, to_curr)
        if result is None:
            await m.answer(t("convert_error", lang))
            return
        await m.answer(f"🔄 {amount} {from_curr.upper()} ≈ {result:.2f} {to_curr.upper()}")
    except Exception as e:
        await m.answer(f"Error: {e}")

async def handle_symbol_query(m, lang, symbol):
    """Обработка запроса по тикеру/символу."""
    coin_id = await resolve_coin_id(symbol)
    if coin_id:
        price = await get_price(coin_id, vs_currency="usd")
        if price is None:
            await m.answer(t("price_not_found", lang, symbol=symbol))
        else:
            trend = {"chart": "▂█ ▃▂ ▅▆"}
            symbol_meta = COIN_META.get(coin_id, {})
            emoji = symbol_meta.get("symbol", "")
            ticker = symbol_meta.get("ticker", symbol)
            name = coin_id.capitalize()
            sent = await m.answer(
                f"💰 {name} {emoji} ({ticker})\n"
                f"Current price: ${price:.2f} USD 📊\n"
                f"Trend:  {trend['chart']}"
            )
            await track_and_cleanup_messages(sent, m.state)
        return True
    return False

async def handle_stock_query(m, lang, symbol):
    """Обработка запроса по акции."""
    if symbol in TOP_10_STOCKS:
        price = await get_stock_price(symbol)
        if price is None:
            await m.answer(t("price_not_found", lang, symbol=symbol))
        else:
            blocks = '▁▂▃▄▅▆▇█'
            trend = ''.join(random.choice(blocks) for _ in range(10))
            await m.answer(
                f"📈 {symbol}\n"
                f"Current price: ${price:.2f} USD 📊\n"
                f"Trend: {trend}"
            )
        return True
    return False

@dp.message(F.text)
async def handle_text(m: types.Message, state: FSMContext):
    """Главный обработчик текстовых сообщений."""
    text = m.text.strip()
    lang = get_user_language(m.from_user.id)
    low = text.lower()

    add_history(m.from_user.id, {
        "type": "text",
        "query": m.text,
        "timestamp": datetime.utcnow().isoformat()
    })

    parts = text.split()
    if low.startswith("convert") and len(parts) == 5 and parts[3].lower() == "to":
        await handle_convert_command(m, lang, parts)
        return
    elif low.startswith("convert"):
        await m.answer(t("invalid_format", lang))
        return

    symbol = text.upper()
    if await handle_symbol_query(m, lang, symbol):
        return
    if await handle_stock_query(m, lang, symbol):
        return

    await m.answer(t("unknown_command", lang))

# === ФОНОВАЯ ПРОВЕРКА АЛЕРТОВ ===

async def price_alert_worker():
    """Фоновая задача для проверки алертов."""
    import sqlite3
    while True:
        conn = sqlite3.connect("user_profiles.db")
        c = conn.cursor()
        c.execute("SELECT user_id FROM profiles")
        user_ids = [row[0] for row in c.fetchall()]
        conn.close()
        for user_id in user_ids:
            profile = get_profile(user_id)
            alerts = profile["preferences"].get("alerts", [])
            to_remove = []
            for alert in alerts:
                coin = alert["coin"]
                target = alert["target"]
                direction = alert.get("direction", "above")
                try:
                    coin_id = await resolve_coin_id(coin)
                    if not coin_id:
                        continue
                    price = await get_price(coin_id, "usd")
                    if price is None:
                        continue
                    if (direction == "above" and price >= target) or (direction == "below" and price <= target):
                        await bot.send_message(
                            user_id,
                            t("alert_triggered", get_user_language(user_id), coin=coin, price=price, target=target, direction=direction)
                        )
                        to_remove.append(alert)
                except Exception as e:
                    print(f"ALERT API ERROR: {e}")
            if to_remove:
                profile["preferences"]["alerts"] = [a for a in alerts if a not in to_remove]
                save_profile(profile)
        await asyncio.sleep(60)

# === СТАРТ ===

async def main():
    """Точка входа в приложение."""
    print("main: init_session")
    await init_session()
    print("main: set_bot_commands")
    await set_bot_commands()
    print("Starting polling...")
    asyncio.create_task(price_alert_worker())
    try:
        await dp.start_polling(bot)
    except Exception as e:
        print("ERROR:", e)
    finally:
        await close_session()

if __name__ == "__main__":
    asyncio.run(main())
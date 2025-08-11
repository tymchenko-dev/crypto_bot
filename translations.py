# translations.py

LANGUAGES = {
    "en": "English",
    "fr": "Français",
    "de": "Deutsch",
    "it": "Italiano",
    "ru": "Русский",
    "uk": "Українська"
}

COMMANDS = {
    "change_language": {
        "en": "change language",
        "fr": "changer la langue",
        "de": "sprache ändern",
        "it": "cambia lingua",
        "ru": "сменить язык",
        "uk": "змінити мову",
    },
    "stocks": {
        "en": "stocks",
        "fr": "actions",
        "de": "aktien",
        "it": "azioni",
        "ru": "акции",
        "uk": "акції",
    },
    "news": {
        "en": "news",
        "fr": "actualités",
        "de": "nachrichten",
        "it": "notizie",
        "ru": "новости",
        "uk": "новини",
    },
    # Добавьте другие команды по необходимости
}

MESSAGES = {
    "invalid_format": {
        "en": "Invalid format. Please use: convert <amount> <from_currency> to <to_currency>",
        "fr": "Format invalide. Utilisez : convert <amount> <from_currency> to <to_currency>",
        "de": "Ungültiges Format. Bitte benutze: convert <amount> <from_currency> to <to_currency>",
        "it": "Formato non valido. Usa: convert <amount> <from_currency> to <to_currency>",
        "ru": "Неверный формат. Используйте: convert <amount> <from_currency> to <to_currency>",
        "uk": "Неправильний формат. Використовуйте: convert <amount> <from_currency> to <to_currency>",
    },
    "welcome": {
         "en": (
            "Welcome! I am a crypto and stocks bot.\n\n"
            "Choose a cryptocurrency or stock from the menu, or type its name or ticker to get the price.\n"
            "You can search for any coin or stock simply by writing its name or ticker symbol.\n"
            "The trend graph shows simulated movement over the last 7 days.\n\n"
            "Available commands:\n"
            "/start — Restart the bot\n"
            "/change_language — Change language\n"
            "/favorites — Show favorites\n"
            "/add_favorite <COIN> — Add coin or stock to favorites (e.g. /add_favorite BTC)\n"
            "/remove_favorite <COIN> — Remove coin or stock from favorites\n"
            "/history — Show your query history\n"
            "/alert <COIN> <PRICE> <above|below> — Set a price alert (e.g. /alert BTC 70000 above)\n"
            "/alerts — Show your alerts\n"
            "/remove_alert <COIN> — Remove alert for coin or stock\n\n"
            "❗️ For alerts, you must specify direction: above or below."
        ),
        "fr": (
            "Bienvenue ! Je suis un bot crypto et actions.\n\n"
            "Choisissez une cryptomonnaie ou une action dans le menu, ou tapez son nom ou son symbole pour connaître le prix.\n"
            "Vous pouvez rechercher n'importe quelle cryptomonnaie ou action en écrivant simplement son nom ou symbole.\n"
            "Le graphique de tendance montre une évolution simulée sur les 7 derniers jours.\n\n"
            "Commandes disponibles :\n"
            "/start — Redémarrer le bot\n"
            "/changer_la_langue — Changer la langue\n"
            "/favorites — Voir les favoris\n"
            "/add_favorite <COIN> — Ajouter une pièce ou action aux favoris (ex : /add_favorite BTC)\n"
            "/remove_favorite <COIN> — Retirer une pièce ou action des favoris\n"
            "/history — Voir l'historique de vos requêtes\n"
            "/alert <COIN> <PRIX> <above|below> — Définir une alerte de prix (ex : /alert BTC 70000 above)\n"
            "/alerts — Voir vos alertes\n"
            "/remove_alert <COIN> — Supprimer l'alerte pour une pièce ou action\n\n"
            "❗️ Pour les alertes, vous devez spécifier la direction : above (au-dessus) ou below (en-dessous)."
        ),
        "de": (
            "Willkommen! Ich bin ein Krypto- und Aktien-Bot.\n\n"
            "Wähle eine Kryptowährung oder Aktie aus dem Menü oder gib ihren Namen oder Ticker ein, um den Preis zu erfahren.\n"
            "Du kannst jede Kryptowährung oder Aktie suchen, indem du einfach ihren Namen oder Ticker schreibst.\n"
            "Der Trendgraph zeigt eine simulierte Entwicklung der letzten 7 Tage.\n\n"
            "Verfügbare Befehle:\n"
            "/start — Bot neu starten\n"
            "/change_language — Sprache ändern\n"
            "/favorites — Favoriten anzeigen\n"
            "/add_favorite <COIN> — Coin oder Aktie zu Favoriten hinzufügen (z.B. /add_favorite BTC)\n"
            "/remove_favorite <COIN> — Coin oder Aktie aus Favoriten entfernen\n"
            "/history — Deine Anfragehistorie anzeigen\n"
            "/alert <COIN> <PREIS> <above|below> — Preisalarm setzen (z.B. /alert BTC 70000 above)\n"
            "/alerts — Deine Alarme anzeigen\n"
            "/remove_alert <COIN> — Alarm für Coin oder Aktie entfernen\n\n"
            "❗️ Für Alarme musst du die Richtung angeben: above (über) oder below (unter)."
        ),
        "it": (
            "Benvenuto! Sono un bot di criptovalute e azioni.\n\n"
            "Scegli una criptovaluta o un'azione dal menu, oppure digita il nome o il simbolo per conoscerne il prezzo.\n"
            "Puoi cercare qualsiasi criptovaluta o azione semplicemente scrivendo il suo nome o simbolo.\n"
            "Il grafico della tendenza mostra un andamento simulato degli ultimi 7 giorni.\n\n"
            "Comandi disponibili:\n"
            "/start — Riavvia il bot\n"
            "/cambia_lingua — Cambia lingua\n"
            "/favorites — Mostra i preferiti\n"
            "/add_favorite <COIN> — Aggiungi coin o azione ai preferiti (es: /add_favorite BTC)\n"
            "/remove_favorite <COIN> — Rimuovi coin o azione dai preferiti\n"
            "/history — Mostra la cronologia delle tue richieste\n"
            "/alert <COIN> <PREZZO> <above|below> — Imposta un avviso di prezzo (es: /alert BTC 70000 above)\n"
            "/alerts — Mostra i tuoi avvisi\n"
            "/remove_alert <COIN> — Rimuovi l'avviso per coin o azione\n\n"
            "❗️ Per gli avvisi devi specificare la direzione: above (sopra) o below (sotto)."
        ),
        "ru": (
            "Привет! Я крипто- и акционный бот.\n\n"
            "Выберите криптовалюту или акцию из меню или введите её название или тикер, чтобы узнать цену.\n"
            "Вы можете искать любые коины или акции, просто написав их название или тикер.\n"
            "График тренда отображает смоделированную динамику за последние 7 дней.\n\n"
            "Доступные команды:\n"
            "/start — Перезапустить бота\n"
            "/change_language — Сменить язык\n"
            "/favorites — Показать избранное\n"
            "/add_favorite <COIN> — Добавить монету или акцию в избранное (например, /add_favorite BTC)\n"
            "/remove_favorite <COIN> — Удалить монету или акцию из избранного\n"
            "/history — Показать историю ваших запросов\n"
            "/alert <COIN> <ЦЕНА> <above|below> — Установить ценовое оповещение (например, /alert BTC 70000 above)\n"
            "/alerts — Показать ваши оповещения\n"
            "/remove_alert <COIN> — Удалить оповещение для монеты или акции\n\n"
            "❗️ Для оповещений обязательно указывайте направление: above (выше) или below (ниже) цены."
        ),
        "uk": (
            "Привіт! Я бот з криптовалют та акцій.\n\n"
            "Оберіть криптовалюту або акцію з меню або введіть її назву чи тикер, щоб дізнатися ціну.\n"
            "Ви можете шукати будь-які коїни або акції, просто написавши їх назву чи тикер.\n"
            "Графік тренду відображає змодельовану динаміку за останні 7 днів.\n\n"
            "Доступні команди:\n"
            "/start — Перезапустити бота\n"
            "/change_language — Змінити мову\n"
            "/favorites — Показати обране\n"
            "/add_favorite <COIN> — Додати монету або акцію в обране (наприклад, /add_favorite BTC)\n"
            "/remove_favorite <COIN> — Видалити монету або акцію з обраного\n"
            "/history — Показати історію ваших запитів\n"
            "/alert <COIN> <ЦІНА> <above|below> — Встановити цінове сповіщення (наприклад, /alert BTC 70000 above)\n"
            "/alerts — Показати ваші сповіщення\n"
            "/remove_alert <COIN> — Видалити сповіщення для монети або акції\n\n"
            "❗️ Для сповіщень обов'язково вказуйте напрямок: above (вище) або below (нижче) ціни."
        ),
    },
    "language_prompt": {
        "en": "Choose your language:",
        "fr": "Choisissez votre langue :",
        "de": "Wähle deine Sprache:",
        "it": "Scegli la tua lingua:",
        "ru": "Выберите язык:",
        "uk": "Оберіть мову:",
    },
    "price_not_found": {
        "en": "Price for {symbol} not found.",
        "fr": "Prix pour {symbol} introuvable.",
        "de": "Preis für {symbol} nicht gefunden.",
        "it": "Prezzo per {symbol} non trovato.",
        "ru": "Цена для {symbol} не найдена.",
        "uk": "Ціну для {symbol} не знайдено.",
    },
     "usage_add_favorite": {
        "en": "Usage: /add_favorite <COIN>",
        "fr": "Utilisation : /add_favorite <COIN>",
        "de": "Verwendung: /add_favorite <COIN>",
        "it": "Uso: /add_favorite <COIN>",
        "ru": "Использование: /add_favorite <COIN>",
        "uk": "Використання: /add_favorite <COIN>",
    },
    "usage_remove_favorite": {
        "en": "Usage: /remove_favorite <COIN>",
        "fr": "Utilisation : /remove_favorite <COIN>",
        "de": "Verwendung: /remove_favorite <COIN>",
        "it": "Uso: /remove_favorite <COIN>",
        "ru": "Использование: /remove_favorite <COIN>",
        "uk": "Використання: /remove_favorite <COIN>",
    },
    "usage_alert": {
        "en": "Usage: /alert <COIN> <PRICE> [above|below]",
        "fr": "Utilisation : /alert <COIN> <PRIX> [above|below]",
        "de": "Verwendung: /alert <COIN> <PREIS> [above|below]",
        "it": "Uso: /alert <COIN> <PREZZO> [above|below]",
        "ru": "Использование: /alert <COIN> <ЦЕНА> [above|below]",
        "uk": "Використання: /alert <COIN> <ЦІНА> [above|below]",
    },
    "alert_direction_error": {
        "en": "Direction must be 'above' or 'below'.",
        "fr": "La direction doit être 'above' ou 'below'.",
        "de": "Richtung muss 'above' oder 'below' sein.",
        "it": "La direzione deve essere 'above' o 'below'.",
        "ru": "Направление должно быть 'above' или 'below'.",
        "uk": "Напрям має бути 'above' або 'below'.",
    },
    "invalid_price": {
        "en": "Invalid price.",
        "fr": "Prix invalide.",
        "de": "Ungültiger Preis.",
        "it": "Prezzo non valido.",
        "ru": "Неверная цена.",
        "uk": "Неправильна ціна.",
    },
    "alert_set": {
        "en": "Alert set for {coin} at ${price:.2f} ({direction})",
        "fr": "Alerte définie pour {coin} à ${price:.2f} ({direction})",
        "de": "Alarm für {coin} bei ${price:.2f} ({direction}) gesetzt",
        "it": "Avviso impostato per {coin} a ${price:.2f} ({direction})",
        "ru": "Оповещение для {coin} на ${price:.2f} ({direction}) установлено",
        "uk": "Сповіщення для {coin} на ${price:.2f} ({direction}) встановлено",
    },
    "alert_removed": {
        "en": "Alert for {coin} removed.",
        "fr": "Alerte pour {coin} supprimée.",
        "de": "Alarm für {coin} entfernt.",
        "it": "Avviso per {coin} rimosso.",
        "ru": "Оповещение для {coin} удалено.",
        "uk": "Сповіщення для {coin} видалено.",
    },
    "your_favorites": {
        "en": "⭐️ Your favorites:",
        "fr": "⭐️ Vos favoris :",
        "de": "⭐️ Deine Favoriten:",
        "it": "⭐️ I tuoi preferiti:",
        "ru": "⭐️ Ваше избранное:",
        "uk": "⭐️ Ваші обрані:",
    },
    "no_favorites": {
        "en": "You have no favorites yet.",
        "fr": "Vous n'avez pas encore de favoris.",
        "de": "Du hast noch keine Favoriten.",
        "it": "Non hai ancora preferiti.",
        "ru": "У вас пока нет избранного.",
        "uk": "У вас ще немає обраних.",
    },
    "added_to_favorites": {
        "en": "Added {coin} to favorites.",
        "fr": "{coin} ajouté aux favoris.",
        "de": "{coin} zu Favoriten hinzugefügt.",
        "it": "{coin} aggiunto ai preferiti.",
        "ru": "{coin} добавлен в избранное.",
        "uk": "{coin} додано до обраних.",
    },
    "removed_from_favorites": {
        "en": "Removed {coin} from favorites.",
        "fr": "{coin} retiré des favoris.",
        "de": "{coin} aus Favoriten entfernt.",
        "it": "{coin} rimosso dai preferiti.",
        "ru": "{coin} удалён из избранного.",
        "uk": "{coin} видалено з обраних.",
    },
    "your_history": {
        "en": "🕓 Your last queries:",
        "fr": "🕓 Vos dernières requêtes :",
        "de": "🕓 Deine letzten Anfragen:",
        "it": "🕓 Le tue ultime richieste:",
        "ru": "🕓 Ваши последние запросы:",
        "uk": "🕓 Ваші останні запити:",
    },
    "no_history": {
        "en": "No history yet.",
        "fr": "Aucun historique pour l'instant.",
        "de": "Noch keine Historie.",
        "it": "Nessuna cronologia ancora.",
        "ru": "История пуста.",
        "uk": "Історія порожня.",
    },
    "your_alerts": {
        "en": "Your alerts:",
        "fr": "Vos alertes :",
        "de": "Deine Alarme:",
        "it": "I tuoi avvisi:",
        "ru": "Ваши оповещения:",
        "uk": "Ваші сповіщення:",
    },
    "no_alerts": {
        "en": "No alerts set.",
        "fr": "Aucune alerte définie.",
        "de": "Keine Alarme gesetzt.",
        "it": "Nessun avviso impostato.",
        "ru": "Нет установленных оповещений.",
        "uk": "Немає встановлених сповіщень.",
    },
     "alert_triggered": {
        "en": "🔔 {coin} has reached ${price:.2f} (target was ${target}, direction: {direction})",
        "fr": "🔔 {coin} a atteint ${price:.2f} (objectif était ${target}, direction : {direction})",
        "de": "🔔 {coin} hat ${price:.2f} erreicht (Ziel war ${target}, Richtung: {direction})",
        "it": "🔔 {coin} ha raggiunto ${price:.2f} (target era ${target}, direzione: {direction})",
        "ru": "🔔 {coin} достиг(ла) ${price:.2f} (цель была ${target}, направление: {direction})",
        "uk": "🔔 {coin} досяг(ла) ${price:.2f} (ціль була ${target}, напрям: {direction})",
    },
    "unknown_command": {
        "en": "Unknown command or symbol.",
        "fr": "Commande ou symbole inconnu.",
        "de": "Unbekannter Befehl oder Symbol.",
        "it": "Comando o simbolo sconosciuto.",
        "ru": "Неизвестная команда или символ.",
        "uk": "Невідома команда або символ.",
    },
    "timeout_error": {
        "en": "Request timed out. Please try again later.",
        "fr": "Délai d'attente dépassé. Veuillez réessayer plus tard.",
        "de": "Zeitüberschreitung. Bitte versuchen Sie es später erneut.",
        "it": "Tempo scaduto. Riprova più tardi.",
        "ru": "Время ожидания истекло. Попробуйте позже.",
        "uk": "Час очікування вичерпано. Спробуйте пізніше.",
    },
    "price": {
        "en": "Current price of {name}: ${price}",
        "fr": "Prix actuel de {name} : ${price}",
        "de": "Aktueller Preis von {name}: ${price}",
        "it": "Prezzo attuale di {name}: ${price}",
        "ru": "Цена {name} сейчас: ${price}",
        "uk": "Ціна {name} зараз: ${price}",
    },
    "period_prompt": {
        "en": "Select trend period:",
        "fr": "Sélectionnez la période de tendance :",
        "de": "Wähle den Trendzeitraum:",
        "it": "Seleziona il periodo di tendenza:",
        "ru": "Выберите период тренда:",
        "uk": "Оберіть період тренду:",
    },
    "trend_days_label": {
        "en": "Trend ({days}d)",
        "fr": "Tendance ({days}j)",
        "de": "Trend ({days}T)",
        "it": "Tendenza ({days}g)",
        "ru": "Тренд ({days}дн)",
        "uk": "Тренд ({days}дн)",
    },
    "stocks_welcome": {
        "en": "Top 10 stocks. You can also type ticker to get current price.",
        "fr": "Top 10 des actions. Vous pouvez aussi taper un symbole pour obtenir le prix actuel.",
        "de": "Top 10 Aktien. Sie können auch das Tickersymbol eingeben, um den aktuellen Preis zu erhalten.",
        "it": "Top 10 azioni. Puoi anche digitare il simbolo per ottenere il prezzo attuale.",
        "ru": "Топ-10 акций. Также можно ввести тикер для получения текущей цены.",
        "uk": "Топ-10 акцій. Також можна ввести тикер для отримання поточної ціни.",
    },
    "choose_crypto": {
        "en": "Please choose a cryptocurrency:",
        "fr": "Veuillez choisir une cryptomonnaie :",
        "de": "Bitte wählen Sie eine Kryptowährung:",
        "it": "Per favore scegli una criptovaluta:",
        "ru": "Пожалуйста, выберите криптовалюту:",
        "uk": "Будь ласка, оберіть криптовалюту:",
    },
    "choose_stocks": {
        "en": "Please choose a stock:",
        "fr": "Veuillez choisir une action:",
        "de": "Bitte wählen Sie eine Aktie:",
        "it": "Per favore scegli un'azione:",
        "ru": "Пожалуйста, выберите акцию:",
        "uk": "Будь ласка, оберіть акцію:",
    },
    "convert_prompt": {
        "en": "Enter amount and currencies to convert (e.g. 'convert 0.5 BTC to USD'):",
        "fr": "Entrez le montant et les devises à convertir (ex : 'convert 0.5 BTC to USD') :",
        "de": "Geben Sie Betrag und Währungen zum Konvertieren ein (z.B. 'convert 0.5 BTC to USD'):",
        "it": "Inserisci l'importo e le valute da convertire (es: 'convert 0.5 BTC to USD'):",
        "ru": "Введите сумму и валюты для конвертации (например, 'convert 0.5 BTC to USD'):",
        "uk": "Введіть суму та валюти для конвертації (наприклад, 'convert 0.5 BTC to USD'):",
    },
    "convert_result": {
        "en": "{amount} {from_cur} = {result:.2f} {to_cur}",
        "fr": "{amount} {from_cur} = {result:.2f} {to_cur}",
        "de": "{amount} {from_cur} = {result:.2f} {to_cur}",
        "it": "{amount} {from_cur} = {result:.2f} {to_cur}",
        "ru": "{amount} {from_cur} = {result:.2f} {to_cur}",
        "uk": "{amount} {from_cur} = {result:.2f} {to_cur}",
    },
    "convert_error": {
        "en": "Conversion failed or invalid currency.",
        "fr": "Conversion échouée ou devise invalide.",
        "de": "Konvertierung fehlgeschlagen oder ungültige Währung.",
        "it": "Conversione fallita o valuta non valida.",
        "ru": "Ошибка конвертации или неверная валюта.",
        "uk": "Помилка конвертації або неправильна валюта.",
    },
    "convert_instructions": {
        "en": "Please enter conversion in format: convert <amount> <from_currency> to <to_currency>\nExample: convert 10 BTC to ETH",
    },
    "invalid_amount": {
        "en": "Invalid amount. Please enter a valid number.",
    },
    "coin_not_found": {
        "en": "Coin not found: {coin}",
    },
    "conversion_failed": {
        "en": "Conversion failed. Please try again later.",
    },
    "crypto_news": {
        "en": "📰 Latest crypto news:",
        "fr": "📰 Dernières actualités crypto :",
        "de": "📰 Neueste Krypto-Nachrichten:",
        "it": "📰 Ultime notizie crypto:",
        "ru": "📰 Последние новости крипты:",
        "uk": "📰 Останні новини крипти:",
    },
    "no_news_found": {
        "en": "No news found at the moment.",
        "fr": "Aucune actualité pour le moment.",
        "de": "Zurzeit keine Nachrichten gefunden.",
        "it": "Nessuna notizia al momento.",
        "ru": "Новостей нет в данный момент.",
        "uk": "Новин наразі немає.",
    },
}

MESSAGES.update({
    "select_crypto": {
        "en": "Please select a cryptocurrency:",
        "fr": "Veuillez choisir une cryptomonnaie :",
        "de": "Bitte wählen Sie eine Kryptowährung:",
        "it": "Per favore scegli una criptovaluta:",
        "ru": "Пожалуйста, выберите криптовалюту:",
        "uk": "Будь ласка, оберіть криптовалюту:",
    },
})
# Можно добавить другие сообщения по аналогии, если потребуется.
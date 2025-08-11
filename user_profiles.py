import sqlite3
import json
import logging
from typing import Any, Dict, List, Optional

DB_PATH = "user_profiles.db"
logger = logging.getLogger(__name__)

def init_db() -> None:
    """
    Initialize the SQLite database and create the profiles table if it does not exist.
    """
    try:
        with sqlite3.connect(DB_PATH) as conn:
            c = conn.cursor()
            c.execute("""
                CREATE TABLE IF NOT EXISTS profiles (
                    user_id INTEGER PRIMARY KEY,
                    history TEXT,
                    favorites TEXT,
                    preferences TEXT
                )
            """)
            conn.commit()
    except Exception as e:
        logger.error(f"init_db error: {e}")

def get_profile(user_id: int) -> Dict[str, Any]:
    """
    Retrieve a user profile from the database. If not found, return a default profile.
    """
    try:
        with sqlite3.connect(DB_PATH) as conn:
            c = conn.cursor()
            c.execute("SELECT history, favorites, preferences FROM profiles WHERE user_id=?", (user_id,))
            row = c.fetchone()
        if row:
            history = json.loads(row[0]) if row[0] else []
            favorites = json.loads(row[1]) if row[1] else []
            preferences = json.loads(row[2]) if row[2] else {}
            return {"user_id": user_id, "history": history, "favorites": favorites, "preferences": preferences}
        else:
            return {"user_id": user_id, "history": [], "favorites": [], "preferences": {}}
    except Exception as e:
        logger.error(f"get_profile error: {e}")
        return {"user_id": user_id, "history": [], "favorites": [], "preferences": {}}

def save_profile(profile: Dict[str, Any]) -> None:
    """
    Save or update a user profile in the database.
    """
    try:
        with sqlite3.connect(DB_PATH) as conn:
            c = conn.cursor()
            c.execute("""
                INSERT OR REPLACE INTO profiles (user_id, history, favorites, preferences)
                VALUES (?, ?, ?, ?)
            """, (
                profile["user_id"],
                json.dumps(profile["history"]),
                json.dumps(profile["favorites"]),
                json.dumps(profile["preferences"])
            ))
            conn.commit()
    except Exception as e:
        logger.error(f"save_profile error: {e}")

def add_history(user_id: int, entry: Any) -> None:
    """
    Add an entry to the user's history. Only the last 50 entries are kept.
    """
    profile = get_profile(user_id)
    profile["history"].append(entry)
    profile["history"] = profile["history"][-50:]
    save_profile(profile)

def add_favorite(user_id: int, coin: str) -> None:
    """
    Add a coin to the user's favorites (case-insensitive).
    """
    coin = coin.lower()
    profile = get_profile(user_id)
    if coin not in [c.lower() for c in profile["favorites"]]:
        profile["favorites"].append(coin)
    save_profile(profile)

def remove_favorite(user_id: int, coin: str) -> None:
    """
    Remove a coin from the user's favorites (case-insensitive).
    """
    coin = coin.lower()
    profile = get_profile(user_id)
    profile["favorites"] = [c for c in profile["favorites"] if c.lower() != coin]
    save_profile(profile)

def set_preference(user_id: int, key: str, value: Any) -> None:
    """
    Set a user preference.
    """
    profile = get_profile(user_id)
    profile["preferences"][key] = value
    save_profile(profile)

def get_alerts(user_id: int) -> List[Dict[str, Any]]:
    """
    Get all alerts for a user.
    """
    profile = get_profile(user_id)
    return profile["preferences"].get("alerts", [])

def add_alert(user_id: int, coin: str, target_price: float, direction: str = "above") -> None:
    """
    Add a price alert for a coin for the user.
    """
    coin = coin.upper()
    profile = get_profile(user_id)
    alerts = profile["preferences"].get("alerts", [])
    alerts.append({
        "coin": coin,
        "target": float(target_price),
        "direction": direction  # "above" or "below"
    })
    profile["preferences"]["alerts"] = alerts
    save_profile(profile)

def remove_alert(user_id: int, coin: str) -> None:
    """
    Remove all alerts for a coin for the user.
    """
    coin = coin.upper()
    profile = get_profile(user_id)
    alerts = profile["preferences"].get("alerts", [])
    alerts = [a for a in alerts if a["coin"] != coin]
    profile["preferences"]["alerts"]
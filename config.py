import os
from datetime import timedelta, timezone
from zoneinfo import ZoneInfo

# ====== Asosiy sozlamalar (Render Environment bo'lsa, o'sha ustun turadi) ======
API_ID = int(os.getenv("API_ID", "39137299"))
API_HASH = os.getenv("API_HASH", "e67d098704ca5ce1f4a33a2b33e97f89")
BOT_TOKEN = os.getenv("BOT_TOKEN", "9268503477:AAEgumOj9dlPTlYW3-azhNEe3MGTa1vg2aE")
OWNER_ID = int(os.getenv("OWNER_ID", "8426582765"))
SESSION_STRING = os.getenv(
    "SESSION_STRING",
    "",
)
DATA_DIR = os.getenv("DATA_DIR", ".")
PORT = int(os.getenv("PORT", "10000"))
SELF_URL = os.getenv("RENDER_EXTERNAL_URL", "").strip().rstrip("/")
DEFAULT_TZ_NAME = os.getenv("TZ_NAME", "Asia/Tashkent")
try:
    TZ = ZoneInfo(DEFAULT_TZ_NAME)
except Exception:
    TZ = timezone(timedelta(hours=5))
DEVICE = os.getenv("DEVICE_MODEL", "Samsung Galaxy S26")
SYSTEM_VERSION = os.getenv("SYSTEM_VERSION", "Android 16")
APP_VERSION = os.getenv("APP_VERSION", "12.0.0")
# ==============================================================================

os.makedirs(DATA_DIR, exist_ok=True)
DB_PATH = os.path.join(DATA_DIR, "factory.db")

GREET_DEFAULT = [
    "Hello",
    "안녕하세요",
    "Привет, здравствуйте!",
    "Ассалом Алейкум, онлайн болсам алокага чикаман).",
]

DEFAULTS = {
    # Asosiy funksiyalar (birinchi ulanganda hammasi o'chiq)
    "greet": "0",
    "name_clock": "0",
    "bio": "0",
    "edits": "0",
    "deletes": "0",
    "archive": "0",
    "hide_online": "0",
    "always_online": "0",
    "auto_read": "0",
    "afk": "0",
    "kw_reply": "0",
    "ttl_save": "0",
    "dot_cmds": "0",
    "group_track": "0",
    "track_outgoing_del": "0",
    "paused": "0",
    # Soat sozlamalari (Ism)
    "name_text": "",
    "name_mode": "after",
    "name_font": "normal",
    "name_sep": "colon",
    "name_frame": "none",
    "name_fmt": "24",
    "name_custom_digits": "",
    "name_template": "",
    # Soat sozlamalari (Bio)
    "bio_text": "da ham meni hayolimdasan",
    "bio_mode": "before",
    "bio_font": "normal",
    "bio_sep": "colon",
    "bio_frame": "none",
    "bio_fmt": "24",
    "bio_custom_digits": "",
    "bio_template": "",
    # Vaqt mintaqasi (har bir akkaunt uchun alohida)
    "tz": DEFAULT_TZ_NAME,
    # Salomlashish sozlamalari
    "greet_steps": '["Hello", "안녕하세요", "Привет, здравствуйте!", "Ассалом Алейкум, онлайн болсам алокага чикаман)."]',
    "greet_delay": "1.5",
    "greet_react": "",
    "greet_cooldown": "day",      # day | 1h | 6h | 12h | once | always
    "greet_audience": "all",      # all | non_contacts | contacts
    # AFK / Avto-javob
    "afk_text": "Hozir bandman. Bo'shaganimda albatta javob beraman.",
    "afk_cooldown": "3600",       # soniyada (default 1 soat)
    # Avto o'qish kechikishi
    "auto_read_delay": "0",
    # Kalit so'z javoblari cooldown
    "kw_cooldown": "30",
}

TOGGLE_KEYS = [
    ("greet", "Salomlashish"),
    ("name_clock", "Ismda soat"),
    ("bio", "Bioda soat"),
    ("edits", "Tahrir kuzatuv"),
    ("deletes", "O'chirish kuzatuv"),
    ("archive", "Arxivlash"),
    ("hide_online", "Online yashirish"),
    ("always_online", "Doim online"),
    ("auto_read", "Avto o'qish"),
    ("afk", "AFK avto-javob"),
    ("kw_reply", "Kalit so'zlar"),
    ("ttl_save", "TTL media saqlash"),
    ("dot_cmds", "Dot buyruqlar"),
    ("group_track", "Guruh kuzatuv"),
    ("track_outgoing_del", "O'z xabari (del)"),
]

LABELS = dict(TOGGLE_KEYS)

MODE_LBL = {
    "after": "ism + soat",
    "before": "soat + ism",
    "only": "faqat soat",
}
MODE_NEXT = {"after": "before", "before": "only", "only": "after"}

FMT_LBL = {
    "24": "24 soat (14:35)",
    "12": "12 soat (02:35)",
    "12ap": "12 soat AM/PM",
}
FMT_NEXT = {"24": "12", "12": "12ap", "12ap": "24"}

COOLDOWN_LBL = {
    "day": "1 kun (sana bo'yicha)",
    "1h": "1 soat",
    "6h": "6 soat",
    "12h": "12 soat",
    "once": "Faqat 1 marta",
    "always": "Har xabarga",
}
COOLDOWN_ORDER = ["day", "1h", "6h", "12h", "once", "always"]
COOLDOWN_SECONDS = {
    "1h": 3600,
    "6h": 21600,
    "12h": 43200,
}

AUDIENCE_LBL = {
    "all": "Barchaga",
    "non_contacts": "Kontakt emaslarga",
    "contacts": "Faqat kontaktlarga",
}
AUDIENCE_NEXT = {"all": "non_contacts", "non_contacts": "contacts", "contacts": "all"}

POPULAR_TZS = [
    ("Asia/Tashkent", "Toshkent (UTC+5)"),
    ("Asia/Samarkand", "Samarqand (UTC+5)"),
    ("Asia/Almaty", "Olmaota (UTC+5)"),
    ("Asia/Bishkek", "Bishkek (UTC+6)"),
    ("Asia/Dushanbe", "Dushanbe (UTC+5)"),
    ("Europe/Moscow", "Moskva (UTC+3)"),
    ("Asia/Istanbul", "Istanbul (UTC+3)"),
    ("Asia/Dubai", "Dubay (UTC+4)"),
    ("Asia/Seoul", "Seul (UTC+9)"),
    ("Asia/Tokyo", "Tokio (UTC+9)"),
    ("Europe/London", "London (UTC+0)"),
    ("Europe/Berlin", "Berlin (UTC+1)"),
    ("America/New_York", "Nyu-York (UTC-5)"),
    ("UTC", "UTC (0)"),
]

WEEKDAYS_UZ = ["Dush", "Sesh", "Chor", "Pay", "Jum", "Shan", "Yak"]

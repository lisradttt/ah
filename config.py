import os
from os import getenv
from dotenv import load_dotenv
from OWNER import BOT_TOKEN as OWNER_BOT_TOKEN, OWNER, OWNER_NAME, DATABASE, CHANNEL, GROUP, LOGS, VIDEO

if os.path.exists("local.env"):
    load_dotenv("local.env")

load_dotenv()
admins = {}
user = {}
call = {}
dev = {}
logger = {}
logger_mode = {}
botname = {}
appp = {}
helper = {}



_api_id = getenv("API_ID", None)
try:
    API_ID = int(_api_id) if _api_id else 0
except Exception:
    API_ID = 0

API_HASH = getenv("API_HASH", "")
# prefer BOT_TOKEN from OWNER.py first, then fall back to environment
BOT_TOKEN = OWNER_BOT_TOKEN if OWNER_BOT_TOKEN else getenv("BOT_TOKEN", "")
# prefer Mongo URI from environment or DATABASE var in OWNER
MONGO_DB_URL = getenv("MONGO_DB_URL", DATABASE)
# If OWNER provided in environment, parse it; otherwise use OWNER list from OWNER.py
_owner_env = getenv("OWNER", None)
if _owner_env:
    # Support comma or whitespace separated owners in env
    OWNER = [x.strip() for x in _owner_env.replace("|", ",").split(",") if x.strip()]
# else: use OWNER imported from OWNER.py (no change)

OWNER_NAME = getenv("OWNER_NAME", OWNER_NAME)
CHANNEL = getenv("CHANNEL", CHANNEL)
GROUP = getenv("GROUP", GROUP)
LOGS = getenv("LOGS", LOGS)
VIDEO = getenv("VIDEO", VIDEO)
# Optional default photo to be used in thumbnails/placeholder images.
# If not provided via env, reuse the VIDEO (url) string. Some places expect
# a local file path; ensure code checks exists before removing.
PHOTO = getenv("PHOTO", VIDEO)

import os
from dotenv import load_dotenv

load_dotenv()

PLIVO_AUTH_ID = os.getenv("PLIVO_AUTH_ID")
PLIVO_AUTH_TOKEN = os.getenv("PLIVO_AUTH_TOKEN")

if not PLIVO_AUTH_ID or not PLIVO_AUTH_TOKEN:
    raise SystemExit(
        "Error: Missing Plivo credentials.\n"
        "Please set PLIVO_AUTH_ID and PLIVO_AUTH_TOKEN in your .env file."
    )

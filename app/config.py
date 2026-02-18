import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# --- ASSIGN VARIABLES ---
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
SMTP_EMAIL = os.getenv("SMTP_EMAIL")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

# We keep PUBLIC key if you want to use it later, but PRIVATE is gone.
VAPI_PUBLIC_KEY = os.getenv("VAPI_PUBLIC_KEY") 

# --- SAFETY CHECK (Optional) ---
if not SERPER_API_KEY:
    print("⚠️ WARNING: SERPER_API_KEY is missing in .env file")
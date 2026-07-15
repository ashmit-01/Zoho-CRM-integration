from dotenv import load_dotenv
import os

load_dotenv()

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REFRESH_TOKEN = os.getenv("REFRESH_TOKEN")


ACCOUNTS_URL = os.getenv("ACCOUNTS_URL")
API_BASE_URL = os.getenv("API_BASE_URL")
import requests

from config import (
    CLIENT_ID,
    CLIENT_SECRET,
    REFRESH_TOKEN,
    ACCOUNTS_URL,
)


class ZohoAuth:
    def __init__(self):
        self.access_token = None

    def get_access_token(self):
        url = f"{ACCOUNTS_URL}/oauth/v2/token"

        payload = {
            "refresh_token": REFRESH_TOKEN,
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "grant_type": "refresh_token",
        }
        
        response = requests.post(url, data=payload, timeout=20)

        response.raise_for_status()

        data = response.json()

        if "error" in data:
            raise Exception(f"Zoho OAuth Error: {data}")

        self.access_token = data["access_token"]

        return self.access_token
import requests
from auth import ZohoAuth
from config import API_BASE_URL

class DealService:
    def __init__(self):
        self.auth = ZohoAuth()
    def update_deal(self, deal_id : str, deal_data : dict) -> dict :
        
        access_token = self.auth.get_access_token()
    
        url =f"{API_BASE_URL}/crm/v8/Deals/{deal_id}"

        headers = {
            "Authorization":f"Zoho-oauthtoken {access_token}"
        }

        payload = {
            "data":[
                deal_data
            ]
        }

        try:
            response = requests.put(
                url=url,
                headers=headers,
                json=payload,
                timeout=20
            )

            response.raise_for_status()

            data = response.json()

            return data
        
        except requests.RequestException as e:
            raise Exception(f"Zoho API Error {e}")

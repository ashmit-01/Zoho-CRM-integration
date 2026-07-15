import requests
from auth import ZohoAuth
from config import API_BASE_URL

class ContactsService:
    def __init__(self):
        self.auth = ZohoAuth()
    def search_contact(self, email : str) -> dict | None:

        access_token = self.auth.get_access_token()

        url = f"{API_BASE_URL}/crm/v8/Contacts/search"

        headers = {
            "Authorization":f"Zoho-oauthtoken {access_token}"
        }

        params = {
            "email":email
        }

        try:
            response = requests.get(url=url,headers=headers,params=params,timeout=30)
            response.raise_for_status()
            data = response.json()     

        except requests.RequestException as e:
            raise Exception(f"Zoho API Error: {e}")

        contacts = data.get("data",[])
        if contacts:
            return contacts[0]
        return None
    
    def create_contact(self, contact_data : dict) -> dict:

        access_token = self.auth.get_access_token()
        url = f"{API_BASE_URL}/crm/v8/Contacts"

        headers = {

            "Authorization":f"Zoho-oauthtoken {access_token}"

        }
        payload = {

            "data":[    
             contact_data
            ]

        }
        try:
            response = requests.post(
                
                url=url,
                headers=headers,
                json=payload,
                timeout=10

        )
            response.raise_for_status()
            data = response.json()
            return data
        except requests.RequestException as e:
            raise Exception(f"Zoho API Error: {e}")

    
        


        

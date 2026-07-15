import requests
from auth import ZohoAuth
from config import API_BASE_URL

class NotesService:
    def __init__(self):
        self.auth = ZohoAuth()
    def add_note(self, parent_id : str, note_content : str) -> dict:

        access_token = self.auth.get_access_token()

        url =f"{API_BASE_URL}/crm/v8/Notes"

        headers = {
            "Authorization":f"Zoho-oauthtoken {access_token}"
        }

        payload = {
    "data": [
        {
            "Parent_Id": {
                "module": {
                    "api_name": "Deals"
                },
                "id": parent_id
            },
            "Note_Content": note_content
        }
    ]
}

        try:
            response = requests.post(
                url=url,
                headers=headers,
                json=payload,
                timeout=20
            )

            response.raise_for_status()
            data =response.json()

            return data
        
        except requests.RequestException as e:
            raise
        



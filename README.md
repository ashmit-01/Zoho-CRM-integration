# Zoho CRM Integration

This project implements a Zoho CRM integration using the Zoho CRM V8 REST API and OAuth 2.0.

The integration provides reusable service classes that can be integrated into CATI's backend to automate CRM operations during AI voice conversations.

---

# Features

- OAuth 2.0 Refresh Token Authentication
- Search Contacts
- Create Contacts
- Update Deals
- Add Notes

---

# Project Structure

```
.env.example
.gitignore
auth.py
config.py
contacts.py
deals.py
notes.py
README.md
requirements.txt
```

## File Description

### auth.py
Handles OAuth authentication and generates access tokens using the refresh token.

### config.py
Loads environment variables.

### contacts.py
Provides methods for:
- Search Contact
- Create Contact

### deals.py
Provides methods for:
- Update Deal

### notes.py
Provides methods for:
- Add Notes

---

# Environment Variables

Create a `.env` file.

```env
CLIENT_ID=
CLIENT_SECRET=
REFRESH_TOKEN=

ACCOUNTS_URL=https://accounts.zoho.in
API_BASE_URL=https://www.zohoapis.in
```

---

# Requirements

Install dependencies:

```bash
pip install -r requirements.txt
```

Dependencies:

- requests
- python-dotenv


# Implemented Methods

### ContactsService

- search_contact(email)
- create_contact(contact_data)

### DealsService

- update_deal(deal_id, deal_data)

### NotesService

- add_note(parent_id, note_content)

---

# Technologies Used

- Python
- Requests
- python-dotenv
- Zoho CRM REST API V8
- OAuth 2.0

---

# Author

Ashmit Tiwari
AI Engineer Intern [CATI AI]
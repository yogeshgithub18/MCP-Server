import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOKEN_URL = os.getenv("SALESFORCE_TOKEN_URL")
CLIENT_ID = os.getenv("SALESFORCE_CLIENT_ID")
CLIENT_SECRET = os.getenv("SALESFORCE_CLIENT_SECRET")
USERNAME = os.getenv("SALESFORCE_USERNAME")
PASSWORD = os.getenv("SALESFORCE_PASSWORD")

access_token = None
instance_url = None


def authenticate():
    global access_token, instance_url

    print("🔥 AUTH FUNCTION EXECUTED 🔥")
    print(f"TOKEN_URL: {TOKEN_URL}")
    print(f"USERNAME: {USERNAME}")

    print(f"CLIENT_ID_EXISTS: {CLIENT_ID is not None}")
    print(f"CLIENT_SECRET_EXISTS: {CLIENT_SECRET is not None}")

    if PASSWORD:
        print(f"PASSWORD_LENGTH: {len(PASSWORD)}")
    else:
        print("PASSWORD_LENGTH: PASSWORD IS NONE")

    response = requests.post(
        TOKEN_URL,
        data={
            "grant_type": "password",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "username": USERNAME,
            "password": PASSWORD
        }
    )

    print(f"AUTH_STATUS_CODE: {response.status_code}")
    print(f"AUTH_RESPONSE_TEXT: {response.text}")
    print("CLIENT_ID_START:", CLIENT_ID[:15])

    try:
        data = response.json()
    except Exception as e:
        raise Exception(f"Failed to parse auth response: {response.text}")

    if "access_token" not in data:
        raise Exception(f"Auth failed: {data}")

    access_token = data["access_token"]
    instance_url = data["instance_url"]

    print("✅ ACCESS TOKEN RECEIVED")
    print(f"INSTANCE_URL: {instance_url}")


def get_access_token():
    authenticate()
    return access_token


def get_instance_url():
    authenticate()
    return instance_url
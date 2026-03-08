import os
import base64
import httpx
from datetime import datetime

BASE_URL = "https://sandbox.safaricom.co.ke"

CONSUMER_KEY = os.getenv("MPESA_CONSUMER_KEY")
CONSUMER_SECRET = os.getenv("MPESA_CONSUMER_SECRET")

PASSKEY = os.getenv("MPESA_PASSKEY")
SHORTCODE = os.getenv("MPESA_TILL_OR_SHORTCODE")


async def get_token():

    auth = base64.b64encode(
        f"{CONSUMER_KEY}:{CONSUMER_SECRET}".encode()
    ).decode()

    url = f"{BASE_URL}/oauth/v1/generate?grant_type=client_credentials"

    async with httpx.AsyncClient() as client:

        r = await client.get(
            url,
            headers={"Authorization": f"Basic {auth}"}
        )

        return r.json()["access_token"]


def generate_password():

    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")

    password = base64.b64encode(
        f"{SHORTCODE}{PASSKEY}{timestamp}".encode()
    ).decode()

    return password, timestamp
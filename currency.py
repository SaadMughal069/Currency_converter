import requests
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")

def convert_currency(amount, from_currency, to_currency):

    url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{from_currency}"

    response = requests.get(url)

    print("API KEY:", API_KEY)
    print("Status Code:", response.status_code)
    print("Response:", response.text)

    if response.status_code == 200:

        data = response.json()

        rate = data["conversion_rates"][to_currency]

        return amount * rate

    return None
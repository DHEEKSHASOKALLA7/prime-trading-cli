from binance.client import Client
from config import API_KEY, API_SECRET

def get_client():
    client = Client(API_KEY, API_SECRET)
    
    # Connect to Binance Testnet
    client.API_URL = "https://testnet.binance.vision/api"

    return client
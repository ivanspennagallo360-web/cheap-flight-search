import requests
import os



class DataManager:
    """Handles reading destination and price data from a Google Sheet via the Sheety API."""
    def __init__(self):
        self.sheety_endpoint = os.environ.get("SHEETY_ENDPOINT")
        
    def get_data(self):
        response = requests.get(url=self.sheety_endpoint)
        data = response.json()
        return data["prices"]
        
        
        


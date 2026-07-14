
import os

import requests
from flight_data import FlightData

class FlightSearch:
    """Handles querying the SerpApi Google Flights engine for current flight prices."""
    def __init__(self):
        self.endpoint = "https://serpapi.com/search"
        self.api_key = os.environ.get("SERPAPI_KEY")
        self.type = 2 
        self.engine = "google_flights"
    
    
    def search(self, departure, arrival, date, city):
        
        parameters = {
            "api_key": self.api_key,
            "engine": self.engine,
            "type": self.type,
            "departure_id": departure,
            "arrival_id": arrival,
            "outbound_date": date
        }
        
        try:
            response = requests.get(url=self.endpoint, params=parameters, timeout=5)
            response.raise_for_status()
            data = response.json()
        except requests.exceptions.RequestException as e:
            print(f"Request error: {e}")
            return None
        except ValueError as e:
            print(f"Invalid JSON: {e}")
            return None
        
        best_flights = data.get("best_flights")
        
        if not best_flights:
            return None
        
        price = best_flights[0]["price"]
        
        flight = FlightData(departure_id=departure,
                                 arrival_id=arrival,
                                 outbound_date=date, 
                                 price=price, 
                                 arrival_city=city)
        return flight
        

"""
Entry point for the Cheap Flight Search app.
Loads destination data from Google Sheets, checks current flight prices via SerpApi,
and sends an SMS alert via Twilio when a price drops below the target.
"""

from dotenv import load_dotenv
import os

load_dotenv()

from data_manager import DataManager
from flight_search import FlightSearch
from notification_manager import NotificationManager
from datetime import datetime, timedelta



search_flight = FlightSearch()
sheety_data = DataManager()

DAYS_AHEAD_TO_SEARCH = 30
DEPARTURE_AIRPORT_ID = "BEG"


ACCOUNT_SID = os.environ.get("TWILIO_ACCOUNT_SID")
AUTH_TOKEN = os.environ.get("TWILIO_AUTH_TOKEN")
TWILIO_NUMBER = os.environ.get("TWILIO_NUMBER")
YOUR_NUMBER = os.environ.get("MY_PHONE_NUMBER")

send_message = NotificationManager(acct_sid=ACCOUNT_SID, auth_token=AUTH_TOKEN, twilio_number=TWILIO_NUMBER, your_number=YOUR_NUMBER)



today = datetime.now()
future_date = today + timedelta(days=DAYS_AHEAD_TO_SEARCH)

departure_id = DEPARTURE_AIRPORT_ID
date = future_date.strftime("%Y-%m-%d")

for row in sheety_data.get_data():
    city = row["city"]
    iata_code = row["iataCode"]
    lowest_price = row["lowestPrice"]
    
    flight_search = search_flight.search(departure=departure_id, arrival=iata_code, date=date, city=city)
    if flight_search is None:
        continue
    cheapest_flight = flight_search.price
    
    if cheapest_flight < lowest_price:
        message = f"Cheap flight alert\nOnly ${flight_search.price} to fly from {flight_search.departure} to {flight_search.city} on {flight_search.date}"
        send_message.send_message(message=message)

    else:
        print("no match found")
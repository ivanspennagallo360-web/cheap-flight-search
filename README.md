# Cheap Flight Search

An automated flight deal tracker that monitors prices for your chosen destinations and
alerts you the moment a flight drops below your target price.

You maintain a list of destinations and your desired maximum price in a Google Sheet.
The app checks current flight prices against your list and sends you an SMS text
alert whenever it finds a matching deal.

## How it works

1. Reads your destination list (city, airport code, target price) from a Google Sheet via the Sheety API
2. Searches flight prices for a future date (configurable number of days ahead) for each destination using the SerpApi Google Flights engine
3. Compares the cheapest available price against your target price
4. Sends an SMS notification via Twilio when a deal is found

## Tech stack

- Python
- [Sheety](https://sheety.co/) – turns a Google Sheet into a REST API
- [SerpApi](https://serpapi.com/) – Google Flights search results
- [Twilio](https://www.twilio.com/) – SMS notifications

## Setup

1. Clone the repo
   ```
   git clone https://github.com/YOUR-USERNAME/cheap-flight-search.git
   cd cheap-flight-search
   ```
2. Install dependencies
   ```
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your own values:
   ```
   SHEETY_ENDPOINT=your_sheety_endpoint
   SERPAPI_KEY=your_serpapi_key
   TWILIO_ACCOUNT_SID=your_twilio_sid
   TWILIO_AUTH_TOKEN=your_twilio_auth_token
   TWILIO_NUMBER=your_twilio_phone_number
   MY_PHONE_NUMBER=your_verified_phone_number
   ```
4. Set up your Google Sheet with columns: `city`, `iataCode`, `lowestPrice`, and connect it to Sheety to get your endpoint.
5. In `main.py`, update the config values at the top to match your setup:
   ```python
   DAYS_AHEAD_TO_SEARCH = 30      # how many days from today to search for flights
   DEPARTURE_AIRPORT_ID = "BEG"   # your departure airport's IATA code
   ```
6. Run the app
   ```
   python main.py
   ```

## Possible future improvements

- Search across a range of dates instead of a single fixed day, to catch the cheapest date in a window
- Accept departure airport and search window as command-line arguments instead of hardcoded constants
- Store found deals to avoid sending duplicate alerts for the same flight
- Add automated tests for the price comparison logic

## Notes

This project was originally built as part of the 100 Days of Code Python course, then
extended with environment-based configuration, error handling, and bug fixes.
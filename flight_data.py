class FlightData:
    """Represents a single flight search result: departure, arrival, date, price, and destination city."""
    def __init__(self, departure_id, arrival_id, outbound_date, price, arrival_city):
        self.departure = departure_id
        self.arrival = arrival_id
        self.date = outbound_date
        self.price = price
        self.city = arrival_city
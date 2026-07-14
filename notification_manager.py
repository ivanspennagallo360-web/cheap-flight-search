from twilio.rest import Client

class NotificationManager:
    """Sends SMS alerts with flight deal details via Twilio."""
    def __init__(self, acct_sid, auth_token, twilio_number, your_number):
        self.acct_sid = acct_sid
        self.auth_token = auth_token
        self.twilio_number = twilio_number
        self.your_number = your_number
    
    def send_message(self, message):
        client = Client(self.acct_sid, self.auth_token)
        text = client.messages.create(
            body=message,
            from_=self.twilio_number,
            to=self.your_number
        )
        
        print(text.status)
        
        
        
        
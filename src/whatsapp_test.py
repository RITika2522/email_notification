from twilio.rest import Client
from config_loader import config  # import the loaded config

twilio_config = config["twilio"]

# Initialize Twilio client
client = Client(twilio_config["account_sid"], twilio_config["auth_token"])

# Send WhatsApp message
message = client.messages.create(
    from_=twilio_config["from_number"],
    body="Hello 👋 This is a test message from your cutie girlfriend!",
    to=twilio_config["to_number"]
)

print("Message sent! SID:", message.sid)

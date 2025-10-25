from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=['POST'])
def whatsapp():
    incoming_msg = request.values.get('Body', '').strip().lower()
    response = MessagingResponse()
    msg = response.message()

    if incoming_msg in ["hi", "hello"]:
        msg.body(
            "👋 Welcome to Fruit Delight!\n"
            "Please choose an option:\n"
            "1️⃣ View Subscription Plans\n"
            "2️⃣ Business Details\n"
            "3️⃣ Talk to Support"
        )
    elif incoming_msg == "1":
        msg.body(
            "📦 Our Subscription Plans:\n"
            "- Daily Plan: ₹49/day\n"
            "- Weekly Plan: ₹299/week\n"
            "- Monthly Plan: ₹999/month"
        )
    elif incoming_msg == "2":
        msg.body(
            "🏢 Fruit Delight is a fresh fruit delivery business. We offer handpicked seasonal fruits at your doorstep. 🍊🍌"
        )
    elif incoming_msg == "3":
        msg.body(
            "📞 Please call us at +91-9876543210 or reply with your query and our team will get back to you!"
        )
    else:
        msg.body(
            "❌ Sorry, I didn't understand that.\nPlease type 'Hi' to see options again."
        )

    return str(response)

if __name__ == "__main__":
    app.run(debug=True)

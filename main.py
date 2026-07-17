from flask import Flask, request, jsonify
from twilio.rest import Client
from twilio.twiml.messaging_response import MessagingResponse
import os
from dotenv import load_dotenv
from message_handler import WhatsAppBotHandler
from database import init_db

# Load environment variables
load_dotenv()

# Initialize Flask app
app = Flask(__name__)

# Initialize database
init_db()

# Twilio Configuration
ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_WHATSAPP_NUMBER = os.getenv('TWILIO_WHATSAPP_NUMBER')

client = Client(ACCOUNT_SID, AUTH_TOKEN)

# Initialize bot handler
bot = WhatsAppBotHandler()

@app.route('/webhook', methods=['POST'])
def webhook():
    """Handle incoming WhatsApp messages."""
    try:
        # Extract incoming message
        incoming_msg = request.values.get('Body', '').strip()
        sender_phone = request.values.get('From', '')
        
        # Process message
        bot_response = bot.process_message(sender_phone, incoming_msg)
        
        # Send response
        resp = MessagingResponse()
        resp.message(bot_response)
        
        return str(resp), 200
    
    except Exception as e:
        print(f"Error: {e}")
        resp = MessagingResponse()
        resp.message("❌ An error occurred. Please try again.")
        return str(resp), 200

@app.route('/send-message', methods=['POST'])
def send_message():
    """Send a WhatsApp message (for testing)."""
    try:
        data = request.json
        to_phone = data.get('to')
        message = data.get('message')
        
        if not to_phone or not message:
            return jsonify({'error': 'Missing to or message'}), 400
        
        # Send message
        twilio_message = client.messages.create(
            from_=TWILIO_WHATSAPP_NUMBER,
            body=message,
            to=to_phone
        )
        
        return jsonify({
            'success': True,
            'message_id': twilio_message.sid
        }), 200
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)

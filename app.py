import logging
import os
from flask import Flask, request, jsonify
from twilio.twiml.messaging_response import MessagingResponse
from config import Config
from session_manager import session_manager
from message_handler import MessageHandler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config.from_object(Config)

# Initialize message handler
message_handler = MessageHandler()

@app.route("/", methods=["GET"])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "service": "Neel Technologies WhatsApp Bot",
        "version": "1.0.0"
    })

@app.route("/whatsapp", methods=["POST"])
def whatsapp_webhook():
    """Main webhook endpoint for Twilio WhatsApp messages"""
    try:
        # Extract message data from Twilio
        incoming_msg = request.values.get('Body', '').strip()
        sender = request.values.get('From', '')
        
        # Extract phone number from sender (remove whatsapp: prefix)
        phone_number = sender.replace('whatsapp:', '') if sender.startswith('whatsapp:') else sender
        
        logger.info(f"Received message from {phone_number}: {incoming_msg}")
        
        # Get user session
        session = session_manager.get_session(phone_number)
        
        # Process message and get response
        response_message, updated_session = message_handler.process_message(incoming_msg, session)
        
        # Update session
        session_manager.update_session(phone_number, updated_session)
        
        # Create Twilio response
        twilio_response = MessagingResponse()
        msg = twilio_response.message()
        msg.body(response_message)
        
        logger.info(f"Sent response to {phone_number}: {response_message[:100]}...")
        
        return str(twilio_response)
        
    except Exception as e:
        logger.error(f"Error processing message: {str(e)}")
        
        # Send error response
        error_response = MessagingResponse()
        error_msg = error_response.message()
        error_msg.body(
            "Sorry, I encountered an error processing your message. "
            "Please try again or contact support if the issue persists."
        )
        
        return str(error_response)

@app.route("/admin/sessions", methods=["GET"])
def get_sessions():
    """Admin endpoint to view all sessions (for debugging/monitoring)"""
    try:
        sessions = session_manager.get_all_sessions()
        return jsonify({
            "total_sessions": len(sessions),
            "sessions": sessions
        })
    except Exception as e:
        logger.error(f"Error retrieving sessions: {str(e)}")
        return jsonify({"error": "Failed to retrieve sessions"}), 500

@app.route("/admin/reset/<phone_number>", methods=["POST"])
def reset_session(phone_number):
    """Admin endpoint to reset a specific user's session"""
    try:
        session_manager.reset_session(phone_number)
        logger.info(f"Reset session for {phone_number}")
        return jsonify({"message": f"Session reset for {phone_number}"})
    except Exception as e:
        logger.error(f"Error resetting session: {str(e)}")
        return jsonify({"error": "Failed to reset session"}), 500

@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Endpoint not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f"Internal server error: {str(error)}")
    return jsonify({"error": "Internal server error"}), 500

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    debug = Config.DEBUG
    
    logger.info(f"Starting WhatsApp bot on port {port}")
    logger.info(f"Debug mode: {debug}")
    logger.info(f"Session storage: {Config.SESSION_STORAGE_TYPE}")
    
    app.run(host="0.0.0.0", port=port, debug=debug)

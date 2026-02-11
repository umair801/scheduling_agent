"""WhatsApp Business API Integration"""
import json
from typing import Dict, List, Optional
from datetime import datetime
from enum import Enum
import logging

logger = logging.getLogger(__name__)

class MessageType(Enum):
    TEXT = "text"
    IMAGE = "image"
    INTERACTIVE = "interactive"

class WhatsAppMessage:
    def __init__(self, message_id, from_phone, to_phone, message_type, content, timestamp, conversation_id):
        self.message_id = message_id
        self.from_phone = from_phone
        self.to_phone = to_phone
        self.message_type = message_type
        self.content = content
        self.timestamp = timestamp
        self.conversation_id = conversation_id

class WhatsAppIntegration:
    def __init__(self, api_token: str, phone_number_id: str, business_account_id: str):
        self.api_token = api_token
        self.phone_number_id = phone_number_id
        self.business_account_id = business_account_id
        self.base_url = f"https://graph.instagram.com/v18.0/{phone_number_id}"
        self.conversation_history = {}
        logger.info(f"WhatsApp integration initialized for {phone_number_id}")
    
    def send_text_message(self, recipient_phone: str, message_text: str, context_message_id: Optional[str] = None):
        logger.info(f"Sending text message to {recipient_phone}")
        return {
            "status": "sent",
            "message_id": f"wamid_{recipient_phone}_{int(datetime.now().timestamp())}",
            "timestamp": datetime.now().isoformat()
        }
    
    def send_confirmation_message(self, recipient_phone, appointment_id, start_time, confirmation_code):
        confirmation_text = f"""✅ Appointment Confirmed!
📅 Time: {start_time}
✅ Code: {confirmation_code}
ID: {appointment_id}"""
        
        return self.send_text_message(recipient_phone, confirmation_text)
    
    def send_reminder(self, recipient_phone, appointment_time, reminder_type="24h"):
        reminders = {
            "7d": "Your appointment is coming up in 7 days.",
            "24h": "Reminder: Your appointment is tomorrow!",
            "1h": "Your appointment starts in 1 hour!",
            "urgent": "Your appointment is starting NOW!"
        }
        
        message_text = f"{reminders.get(reminder_type, 'Appointment reminder')}\nTime: {appointment_time}"
        return self.send_text_message(recipient_phone, message_text)

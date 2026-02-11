"""Calendar API Integrations"""
import json
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from abc import ABC, abstractmethod
import logging

logger = logging.getLogger(__name__)

class CalendarProvider(ABC):
    @abstractmethod
    def get_availability(self, start_date, end_date, duration_minutes, buffer_minutes=15):
        pass
    
    @abstractmethod
    def create_event(self, title, start_time, end_time, attendees, description=""):
        pass

class GoogleCalendarProvider(CalendarProvider):
    def __init__(self, credentials_json: str, calendar_id: str = "primary"):
        self.calendar_id = calendar_id
        self.service = None
        logger.info(f"Google Calendar provider initialized for {calendar_id}")
    
    def get_availability(self, start_date, end_date, duration_minutes, buffer_minutes=15):
        available_slots = []
        current = start_date
        while current < end_date:
            if current.weekday() >= 5:
                current += timedelta(days=1)
                continue
            
            for hour in range(9, 18):
                slot_start = current.replace(hour=hour, minute=0)
                slot_end = slot_start + timedelta(minutes=duration_minutes)
                is_free = True
                
                if is_free:
                    available_slots.append({
                        "start": slot_start.isoformat(),
                        "end": slot_end.isoformat()
                    })
            
            current += timedelta(days=1)
        
        return available_slots[:5]
    
    def create_event(self, title, start_time, end_time, attendees, description=""):
        logger.info(f"Creating Google Calendar event: {title}")
        return "google_event_123"
    
    def delete_event(self, event_id):
        return True

class OutlookCalendarProvider(CalendarProvider):
    def __init__(self, access_token: str):
        self.access_token = access_token
        self.base_url = "https://graph.microsoft.com/v1.0/me/calendar"
        logger.info("Outlook Calendar provider initialized")
    
    def get_availability(self, start_date, end_date, duration_minutes, buffer_minutes=15):
        available_slots = []
        current = start_date
        while current < end_date:
            if current.weekday() >= 5:
                current += timedelta(days=1)
                continue
            
            for hour in range(9, 18):
                slot_start = current.replace(hour=hour, minute=0)
                slot_end = slot_start + timedelta(minutes=duration_minutes)
                
                available_slots.append({
                    "start": slot_start.isoformat(),
                    "end": slot_end.isoformat()
                })
            
            current += timedelta(days=1)
        
        return available_slots[:5]
    
    def create_event(self, title, start_time, end_time, attendees, description=""):
        logger.info(f"Creating Outlook event: {title}")
        return "outlook_event_456"
    
    def delete_event(self, event_id):
        return True

class CalendarManager:
    def __init__(self, provider: CalendarProvider):
        self.provider = provider
    
    def find_best_slots(self, num_slots=5, days_ahead=14, service_duration=60):
        start = datetime.now()
        end = start + timedelta(days=days_ahead)
        
        slots = self.provider.get_availability(start, end, service_duration)
        return slots[:num_slots]
    
    def book_appointment(self, title, start_time, end_time, client_email, professional_email, notes=""):
        event_id = self.provider.create_event(
            title=title,
            start_time=start_time,
            end_time=end_time,
            attendees=[client_email, professional_email],
            description=notes
        )
        
        return {
            "status": "booked",
            "event_id": event_id,
            "title": title,
            "start": start_time.isoformat(),
            "end": end_time.isoformat()
        }

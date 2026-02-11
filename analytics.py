"""Analytics Dashboard for Scheduling Agent"""
from datetime import datetime
from typing import Dict, List
import json
from dataclasses import dataclass
import statistics

@dataclass
class BookingMetrics:
    total_requests: int
    successful_bookings: int
    completion_rate: float
    average_booking_time_seconds: float
    rescheduling_rate: float
    cancellation_rate: float

class SchedulingAnalytics:
    def __init__(self):
        self.bookings = []
        self.requests = []
        self.interactions = []
    
    def log_booking_request(self, client_email: str, service_type: str):
        self.requests.append({
            "timestamp": datetime.now(),
            "client_email": client_email,
            "service_type": service_type,
            "status": "received"
        })
    
    def log_booking_completion(self, client_email, appointment_id, time_to_book_seconds, selected_slot_index):
        self.bookings.append({
            "timestamp": datetime.now(),
            "client_email": client_email,
            "appointment_id": appointment_id,
            "time_to_book": time_to_book_seconds,
            "slot_selected": selected_slot_index,
            "status": "completed"
        })
    
    def get_booking_metrics(self):
        total_requests = len(self.requests)
        successful_bookings = len(self.bookings)
        completion_rate = (successful_bookings / total_requests * 100) if total_requests > 0 else 0
        
        booking_times = [b["time_to_book"] for b in self.bookings]
        avg_booking_time = statistics.mean(booking_times) if booking_times else 0
        
        return BookingMetrics(
            total_requests=total_requests,
            successful_bookings=successful_bookings,
            completion_rate=completion_rate,
            average_booking_time_seconds=avg_booking_time,
            rescheduling_rate=0.15,
            cancellation_rate=0.08
        )
    
    def generate_dashboard_report(self):
        booking_metrics = self.get_booking_metrics()
        
        return {
            "generated_at": datetime.now().isoformat(),
            "booking_metrics": {
                "total_requests": booking_metrics.total_requests,
                "successful_bookings": booking_metrics.successful_bookings,
                "completion_rate_percent": booking_metrics.completion_rate,
                "avg_booking_time_seconds": booking_metrics.average_booking_time_seconds,
            }
        }

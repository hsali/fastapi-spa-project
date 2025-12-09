from app.trackers.base import BaseTracker
from app.schemas import TrackingResponse, TrackingEvent

class CallCourierTracker(BaseTracker):

    def track(self, tracking_no: str):
        return TrackingResponse(
            courier="call_courier",
            tracking_no=tracking_no,
            status="delivered",
            message="Delivered to Customer",
            events=[
                TrackingEvent(
                    date="2025-01-09 15:20",
                    status="Delivered",
                    location="Islamabad"
                )
            ]
        )

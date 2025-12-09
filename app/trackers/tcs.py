## This is a mock. In a real integration you'd call the TCS API, parse its JSON/XML, map their statuses to your normalized statuses, create TrackingEvent instances and return them. For now this returns deterministic mock data for testing.
from app.trackers.base import BaseTracker
from app.schemas import TrackingResponse, TrackingEvent

class TCSTracker(BaseTracker):

    def track(self, tracking_no: str):
        return TrackingResponse(
            courier="tcs",
            tracking_no=tracking_no,
            status="in_transit",
            message="Shipment picked by TCS",
            events=[
                TrackingEvent(
                    date="2025-01-10 09:00",
                    status="Picked",
                    location="Lahore"
                ),
                TrackingEvent(
                    date="2025-01-11 14:30",
                    status="In Transit",
                    location="Karachi"
                ),
            ]
        )

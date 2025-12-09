from app.trackers.base import BaseTracker
from app.schemas import TrackingResponse, TrackingEvent

class PostExTracker(BaseTracker):

    def track(self, tracking_no: str):
        return TrackingResponse(
            courier="postex",
            tracking_no=tracking_no,
            status="out_for_delivery",
            message="Shipment out for delivery",
            events=[
                TrackingEvent(
                    date="2025-01-11 08:00",
                    status="Out for Delivery",
                    location="Lahore"
                )
            ]
        )

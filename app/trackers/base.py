from abc import ABC, abstractmethod
from app.schemas import TrackingResponse

class BaseTracker(ABC):
# “all trackers must have a track(tracking_no) method 
# that returns a TrackingResponse.” 
    @abstractmethod
    def track(self, tracking_no: str) -> TrackingResponse:
        pass

#central place to look up the correct tracker for a courier string. If you add more couriers later, add to this dictionary.
from app.trackers.tcs import TCSTracker
from app.trackers.postex import PostExTracker
from app.trackers.callcourier import CallCourierTracker

TRACKER_REGISTRY = {
    "tcs": TCSTracker(),
    "postex": PostExTracker(),
    "call_courier": CallCourierTracker(),
}

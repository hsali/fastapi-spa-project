| Laravel concept | FastAPI equivalent |
|---|---|
| `$courier` parameter | `{courier}` path parameter |
| DB-based courier lookup | Hardcoded dict in config.py |
| switch/case courier selection | TRACKER_REGISTRY |
| Separate Courier Handlers | Separate Python classes (tcs.py, postex.py, etc.) |
| Unified tracking response | TrackingResponse pydantic schema |
| Return JSON | FastAPI returns JSON automatically |
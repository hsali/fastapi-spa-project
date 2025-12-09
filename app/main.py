from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from . import models, schemas, auth, database
from fastapi.middleware.cors import CORSMiddleware
from app.trackers.registry import TRACKER_REGISTRY
from app.schemas import TrackingResponse

app = FastAPI(title="FastAPI SPA Example")

app.mount("/static", StaticFiles(directory="static"), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    database.Base.metadata.create_all(bind=database.engine)


@app.get("/", include_in_schema=False)
def root():
    return FileResponse("static/index.html")


def _parse_request(request: Request):
    """Helper to accept JSON or form-encoded requests."""
    try:
        return request.json()
    except Exception:
        pass


@app.post("/register", response_model=schemas.UserOut)
async def register(request: Request, db: Session = Depends(auth.get_db)):
    # Accept JSON or form data
    data = None
    try:
        data = await request.json()
    except Exception:
        form = await request.form()
        data = dict(form)

    username = data.get("username")
    password = data.get("password")
    email = data.get("email")

    if not username or not password:
        raise HTTPException(status_code=400, detail="username and password required")

    existing = db.query(models.User).filter(models.User.username == username).first()
    if existing:
        raise HTTPException(status_code=400, detail="username already registered")

    user = models.User(
        username=username, email=email, hashed_password=auth.get_password_hash(password)
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.post("/login", response_model=schemas.Token)
async def login(request: Request, db: Session = Depends(auth.get_db)):
    try:
        data = await request.json()
    except Exception:
        form = await request.form()
        data = dict(form)

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        raise HTTPException(status_code=400, detail="username and password required")

    user = db.query(models.User).filter(models.User.username == username).first()
    if not user or not auth.verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = auth.create_access_token({"sub": user.username})
    return JSONResponse({"access_token": access_token, "token_type": "bearer"})


@app.get("/hello")
def hello(current_user: models.User = Depends(auth.get_current_user)):
    return {"message": f"Hello, {current_user.username}!"}


@app.get("/public")
def public():
    return {"message": "This is a public (unprotected) endpoint for testing."}


@app.get("/track/{courier}/{tracking_no}", response_model=TrackingResponse)
def track_shipment(courier: str, tracking_no: str):

    courier = courier.lower()

    if courier not in TRACKER_REGISTRY:
        raise HTTPException(status_code=404, detail="Courier not supported")

    tracker = TRACKER_REGISTRY[courier]

    return tracker.track(tracking_no)
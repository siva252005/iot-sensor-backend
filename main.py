
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas

from database import engine, SessionLocal, Base


# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI application
app = FastAPI(title="IoT Sensor Event Management API")


# Database session dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

    


# POST API - Store IoT sensor event
@app.post("/events", status_code=201)
def create_event(event: schemas.EventCreate, db: Session = Depends(get_db)):

    new_event = models.Event(
        device_id=event.device_id,
        event_time=event.event_time,
        latitude=event.geolocation.latitude,
        longitude=event.geolocation.longitude,
        temperature=event.temperature,
        humidity=event.humidity
    )

    db.add(new_event)
    db.commit()
    db.refresh(new_event)

    return {
        "message": "Event stored successfully",
        "event": {
            "id": new_event.id,
            "device_id": new_event.device_id,
            "event_time": new_event.event_time,
            "latitude": new_event.latitude,
            "longitude": new_event.longitude,
            "temperature": new_event.temperature,
            "humidity": new_event.humidity
        }
    }


# GET API - Retrieve events by device ID
@app.get("/events/{device_id}")
def get_events(device_id: str, db: Session = Depends(get_db)):

    events = db.query(models.Event).filter(
        models.Event.device_id == device_id
    ).all()

    return events


# PUT API - Update existing IoT sensor event
@app.put("/events/{event_id}")
def update_event(
    event_id: int,
    event: schemas.EventCreate,
    db: Session = Depends(get_db)
):

    # Find existing event using event ID
    db_event = db.query(models.Event).filter(
        models.Event.id == event_id
    ).first()

    # Check whether event exists
    if db_event is None:
        raise HTTPException(
            status_code=404,
            detail="Event not found"
        )

    # Update event details
    db_event.device_id = event.device_id
    db_event.event_time = event.event_time
    db_event.latitude = event.geolocation.latitude
    db_event.longitude = event.geolocation.longitude
    db_event.temperature = event.temperature
    db_event.humidity = event.humidity

    # Save updated changes
    db.commit()
    db.refresh(db_event)

    return {
        "message": "Event updated successfully",
        "event": {
            "id": db_event.id,
            "device_id": db_event.device_id,
            "event_time": db_event.event_time,
            "latitude": db_event.latitude,
            "longitude": db_event.longitude,
            "temperature": db_event.temperature,
            "humidity": db_event.humidity
        }
    }

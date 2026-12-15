
from pydantic import BaseModel, Field
from datetime import datetime


# Geolocation schema
class Geolocation(BaseModel):

    latitude: float = Field(ge=-90, le=90)

    longitude: float = Field(ge=-180, le=180)


# Schema for receiving sensor events
class EventCreate(BaseModel):

    device_id: str = Field(min_length=1)

    event_time: datetime

    geolocation: Geolocation

    temperature: float

    humidity: float = Field(ge=0, le=100)

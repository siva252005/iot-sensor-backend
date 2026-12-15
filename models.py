
from sqlalchemy import Column, Integer, String, DateTime, Float
from database import Base


class Event(Base):

    __tablename__ = "events"

    id = Column(Integer, primary_key=True, index=True)

    device_id = Column(String, index=True, nullable=False)

    event_time = Column(DateTime, nullable=False)

    latitude = Column(Float, nullable=False)

    longitude = Column(Float, nullable=False)

    temperature = Column(Float, nullable=False)

    humidity = Column(Float, nullable=False)

from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

class MeasurementBase(BaseModel):
    location_id: int
    parameter: str
    value: float
    unit: str
    timestamp: datetime 

class MeasurementCount(BaseModel):
    location_id: int
    total_count: int

class AverageResponse(BaseModel):
    location_id: int
    parameter: str
    date: str
    average_value: float
from pydantic import BaseModel
from datetime import datetime
from typing import List, Optional

# Pydantic-mallit API:n vasteille

# MeasurementBase-malli mittaustiedolle
class MeasurementBase(BaseModel):
    location_id: int
    parameter: str
    value: float
    unit: str
    timestamp: datetime 
# MeasurementCount-malli mittausten lukumäärää varten
class MeasurementCount(BaseModel):
    location_id: int
    total_count: int
# AverageResponse-malli keskiarvoa varten
class AverageResponse(BaseModel):
    location_id: int
    parameter: str
    date: str
    average_value: float
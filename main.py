from fastapi import FastAPI, HTTPException, Query
from database import get_db_connection
from schemas import MeasurementBase, MeasurementCount, AverageResponse
from typing import List

app = FastAPI(title="OpenAQ Helsinki Air Quality API")


# 1. Hae päivän mittaukset
@app.get("/measurements/{location_id}", response_model=List[MeasurementBase])
def get_daily_measurements(location_id: int, date: str = Query(..., description="Muoto: YYYY-MM-DD")):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    query = "SELECT * FROM measurements WHERE location_id = %s AND DATE(timestamp) = %s"
    cursor.execute(query, (location_id, date))
    results = cursor.fetchall()
    
    cursor.close()
    conn.close()
    return results

# 2. Hae mittausten lukumäärä
@app.get("/measurements/{location_id}/count", response_model=MeasurementCount)
def get_count(location_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = "SELECT COUNT(*) FROM measurements WHERE location_id = %s"
    cursor.execute(query, (location_id,))
    (count,) = cursor.fetchone()
    
    cursor.close()
    conn.close()
    return {"location_id": location_id, "total_count": count}

# 3. Hae päivittäinen keskiarvo
@app.get("/average/{location_id}/{parameter}", response_model=AverageResponse)
def get_average(location_id: int, parameter: str, date: str = Query(..., description="Muoto: YYYY-MM-DD")):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        SELECT AVG(value) FROM measurements 
        WHERE location_id = %s AND parameter = %s AND DATE(timestamp) = %s
    """
    cursor.execute(query, (location_id, parameter, date))
    (avg,) = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if avg is None:
        raise HTTPException(status_code=404, detail="Dataa ei löytynyt kyseisellä haulla.")
        
    return {
        "location_id": location_id,
        "parameter": parameter,
        "date": date,
        "average_value": round(avg, 2)
    }
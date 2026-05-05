from fastapi import FastAPI, HTTPException, Query
from database import get_db_connection
from schemas import MeasurementBase, MeasurementCount, AverageResponse
from typing import List

app = FastAPI(title="OpenAQ Helsinki Air Quality API")

@app.get("/")
def read_root():
    return {
        "tervehdys": "OpenAQ API toimii!",
        "ohje": "Mene osoitteeseen /docs nähdäksesi dokumentaation ja testataksesi rajapintaa."
    }

# 1. Hae päivän mittaukset (Päivitetty JOIN ja haku openaq_id:llä)
@app.get("/measurements/{openaq_id}", response_model=List[MeasurementBase])
def get_daily_measurements(openaq_id: int, date: str = Query(..., description="Muoto: YYYY-MM-DD")):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    query = """
        SELECT m.parameter, m.value, m.unit, m.timestamp, l.openaq_id as location_id
        FROM measurements m
        JOIN locations l ON m.location_id = l.id
        WHERE l.openaq_id = %s AND DATE(m.timestamp) = %s
    """
    cursor.execute(query, (openaq_id, date))
    results = cursor.fetchall()
    
    cursor.close()
    conn.close()
    
    if not results:
        # Virheenhallinta
        raise HTTPException(status_code=404, detail=f"Ei mittauksia openaq_id:lle {openaq_id} päivämäärällä {date}")
        
    return results

# 2. Hae mittausten lukumäärä (Päivitetty JOIN)
@app.get("/measurements/{openaq_id}/count", response_model=MeasurementCount)
def get_count(openaq_id: int):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        SELECT COUNT(*) FROM measurements m
        JOIN locations l ON m.location_id = l.id
        WHERE l.openaq_id = %s
    """
    cursor.execute(query, (openaq_id,))
    (count,) = cursor.fetchone()
    
    cursor.close()
    conn.close()
    return {"location_id": openaq_id, "total_count": count}

# 3. Hae päivittäinen keskiarvo (Päivitetty JOIN)
@app.get("/average/{openaq_id}/{parameter}", response_model=AverageResponse)
def get_average(openaq_id: int, parameter: str, date: str = Query(..., description="Muoto: YYYY-MM-DD")):
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        SELECT AVG(m.value) FROM measurements m
        JOIN locations l ON m.location_id = l.id
        WHERE l.openaq_id = %s AND m.parameter = %s AND DATE(m.timestamp) = %s
    """
    cursor.execute(query, (openaq_id, parameter, date))
    (avg,) = cursor.fetchone()
    
    cursor.close()
    conn.close()
    
    if avg is None:
        raise HTTPException(status_code=404, detail="Dataa ei löytynyt.")
        
    return {
        "location_id": openaq_id,
        "parameter": parameter,
        "date": date,
        "average_value": round(avg, 2)
    }
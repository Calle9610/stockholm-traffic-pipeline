import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from typing import List, Dict
import json

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))

def init_sensor_if_needed(row: Dict, conn):
    conn.execute(text("""
        insert into traffic.sensor (measurement_id, name, road_name, direction, lon, lat)
        values (:mid, :name, :road, :dir, :lon, :lat)
        on conflict (measurement_id) do nothing
    """), {
        "mid": row["measurement_id"],
        "name": "site_" + row["measurement_id"],
        "road": row["road_name"],
        "dir":  row.get("direction"),
        "lon":  row["lon"],
        "lat":  row["lat"],
    })

def write_observations(rows: List[Dict]) -> int:
    if not rows:
        return 0
    # Förbered parametrar (batch)
    params = []
    for r in rows:
        params.append({
            "mid":   r["measurement_id"],
            "ts":    r["ts_utc"],                       # datetime (aware) funkar bra med psycopg2
            "speed": r.get("speed_kmh"),
            "flow":  r.get("flow_veh_h"),
            "occ":   r.get("occupancy_pct"),
            "lon":   r.get("lon"),
            "lat":   r.get("lat"),
            "road":  r.get("road_name"),
            "raw":   json.dumps(r["raw"], ensure_ascii=False),  # skicka som JSON-sträng
        })
    insert_sql = text("""
        insert into traffic.observation
          (measurement_id, ts_utc, speed_kmh, flow_veh_h, occupancy_pct, lon, lat, road_name, raw)
        values
          (:mid, :ts, :speed, :flow, :occ, :lon, :lat, :road, cast(:raw as jsonb))
    """)

    with engine.begin() as conn:
        # Se till att sensorer finns (kan också batchas – men görs här enkelt)
        for r in rows:
            init_sensor_if_needed(r, conn)

        # Batch-insert av observationer
        conn.execute(insert_sql, params)

    return len(rows)

def refresh_materialized_views():
    with engine.begin() as conn:
        conn.execute(text("refresh materialized view traffic.top_segments_hourly;"))

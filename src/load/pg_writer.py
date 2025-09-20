import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
from typing import List, Dict

load_dotenv()
engine = create_engine(os.getenv("DATABASE_URL"))

def init_sensor_if_needed(row: Dict):
    with engine.begin() as conn:
        conn.execute(text("""
            insert into traffic.sensor (measurement_id, name, road_name, direction, lon, lat)
            values (:mid, :name, :road, :dir, :lon, :lat)
            on conflict (measurement_id) do nothing
        """), {
            "mid": row["measurement_id"],
            "name": row["measurement_id"],
            "road": row["road_name"],
            "dir":  row.get("direction"),
            "lon":  row["lon"],
            "lat":  row["lat"],
        })

def write_observations(rows: List[Dict]) -> int:
    if not rows:
        return 0
    inserted = 0
    with engine.begin() as conn:
        for row in rows:
            init_sensor_if_needed(row)
            conn.execute(text("""
                insert into traffic.observation
                  (measurement_id, ts_utc, speed_kmh, flow_veh_h, occupancy_pct, lon, lat, road_name, raw)
                values
                  (:mid, :ts, :speed, :flow, :occ, :lon, :lat, :road, to_jsonb(:raw::json))
            """), {
                "mid": row["measurement_id"],
                "ts":  row["ts_utc"],
                "speed": row["speed_kmh"],
                "flow": row["flow_veh_h"],
                "occ":  row["occupancy_pct"],
                "lon":  row["lon"],
                "lat":  row["lat"],
                "road": row["road_name"],
                "raw":  row["raw"]
            })
            inserted += 1
    return inserted

def refresh_materialized_views():
    with engine.begin() as conn:
        conn.execute(text("refresh materialized view traffic.top_segments_hourly;"))

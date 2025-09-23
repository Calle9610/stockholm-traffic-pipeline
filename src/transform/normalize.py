from datetime import datetime, timezone
from typing import List, Dict
from src.common.utils import parse_wgs84_point

def normalize(records: List[Dict]) -> List[Dict]:
    """
    Tar råposter från Trafikverket API och normaliserar till vårt schema.
    Filtrerar bort uppenbart felaktiga rader.
    """
    out = []
    for r in records:
        # Geo
        wgs = (r.get("Geometry") or {}).get("WGS84")
        lon, lat = (None, None)
        if wgs:
            lon, lat = parse_wgs84_point(wgs)

        # Tid
        ts_raw = r.get("MeasurementTime")
        try:
            # Stötta både "...Z" och med offset
            ts_utc = datetime.fromisoformat(ts_raw.replace("Z", "+00:00")).astimezone(timezone.utc)
        except Exception:
            continue

        site_id = r.get("SiteId")
        lane = r.get("SpecificLane") or "all"

        row = {
            "measurement_id": f"{site_id}:{lane}" if site_id else None,
            "ts_utc": ts_utc,
            "speed_kmh": _safe_float(r.get("AverageVehicleSpeed")),
            "flow_veh_h": _safe_int(r.get("VehicleFlowRate")),
            "lon": lon,
            "lat": lat,
            "road_name": None,  # kan fyllas via annan källa senare
            "direction": r.get("MeasurementSide"),
            "raw": r,
        }

        # Kvalitetsregler
        if not row["measurement_id"]:
            continue
        if row["speed_kmh"] is not None and (row["speed_kmh"] < 0 or row["speed_kmh"] > 200):
            continue
        if row["flow_veh_h"] is not None and row["flow_veh_h"] < 0:
            continue
        if r.get("Deleted") is True:
            continue
        if r.get("DataQuality") and str(r["DataQuality"]).lower() == "bad":
            continue

        out.append(row)
    return out

def _safe_float(x):
    try:
        if x is None or x == "":
            return None
        return float(x)
    except Exception:
        return None

def _safe_int(x):
    try:
        if x is None or x == "":
            return None
        return int(x)
    except Exception:
        return None

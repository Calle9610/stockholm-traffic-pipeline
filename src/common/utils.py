def parse_wgs84_point(wgs: str):
    """
    Exempel: "POINT (18.0686 59.3293)" -> (lon, lat)
    Returnerar (None, None) om parsing misslyckas.
    """
    try:
        inside = wgs.split("(")[1].split(")")[0]
        lon, lat = inside.strip().split()
        return float(lon), float(lat)
    except Exception:
        return None, None

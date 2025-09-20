import requests
from typing import List, Dict

TRV_ENDPOINT = "https://api.trafikinfo.trafikverket.se/v2/data.json"

def build_query_xml(api_key: str, county: str = "01") -> str:
    """
    county "01" = Stockholms län. Justera vid behov.
    Objekt: TrafficFlow. Välj minimala fält för en första körning.
    """
    return f"""
<REQUEST>
  <LOGIN authenticationkey="{api_key}"/>
  <QUERY objecttype="TrafficFlow" schemaversion="1.4">
    <FILTER>
      <IN name="County" value="{county}"/>
    </FILTER>
    <INCLUDE>Id</INCLUDE>
    <INCLUDE>MeasurementTime</INCLUDE>
    <INCLUDE>Speed</INCLUDE>
    <INCLUDE>AverageVehiclesPerHour</INCLUDE>
    <INCLUDE>Geometry.WGS84</INCLUDE>
    <INCLUDE>RoadName</INCLUDE>
    <INCLUDE>Direction</INCLUDE>
  </QUERY>
</REQUEST>
""".strip()

def fetch_traffic(api_key: str, county: str = "01") -> List[Dict]:
    xml = build_query_xml(api_key, county)
    resp = requests.post(
        TRV_ENDPOINT,
        data=xml.encode("utf-8"),
        timeout=30,
        headers={"Content-Type": "text/xml"},
    )
    resp.raise_for_status()
    payload = resp.json()
    # Förväntad struktur: RESPONSE.RESULT[0].TrafficFlow (lista)
    try:
        return payload["RESPONSE"]["RESULT"][0].get("TrafficFlow", [])
    except (KeyError, IndexError, TypeError):
        return []

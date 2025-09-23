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
      <!-- Stockholm = 1 (ibland "01"), men TrafficFlow visar ofta CountyNo som heltal -->
      <IN name="CountyNo" value="1"/>
      <!-- (valfritt) färre rader: senast modifierade sista 15 min -->
      <!-- <GT name="ModifiedTime" value="$dateadd(-00:15:00)"/> -->
    </FILTER>

    <!-- Identifiering & tid -->
    <INCLUDE>SiteId</INCLUDE>
    <INCLUDE>MeasurementTime</INCLUDE>
    <INCLUDE>ModifiedTime</INCLUDE>
    <INCLUDE>MeasurementOrCalculationPeriod</INCLUDE>

    <!-- Mätvärden -->
    <INCLUDE>VehicleFlowRate</INCLUDE>
    <INCLUDE>AverageVehicleSpeed</INCLUDE>
    <INCLUDE>VehicleType</INCLUDE>

    <!-- Position -->
    <INCLUDE>Geometry.WGS84</INCLUDE>
    <INCLUDE>RegionId</INCLUDE>
    <INCLUDE>CountyNo</INCLUDE>

    <!-- Fahrbahn / körfält m.m. -->
    <INCLUDE>SpecificLane</INCLUDE>
    <INCLUDE>MeasurementSide</INCLUDE>

    <!-- Kvalitet/flaggar -->
    <INCLUDE>Deleted</INCLUDE>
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

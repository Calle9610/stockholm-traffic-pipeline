-- Materialiserad vy för aggregering (timnivå)
create materialized view if not exists traffic.top_segments_hourly as
select
  date_trunc('hour', ts_utc)                     as hour_utc,
  coalesce(road_name, measurement_id)            as segment,
  avg(speed_kmh)                                  as avg_speed_kmh,
  avg(flow_veh_h)                                 as avg_flow_veh_h,
  count(*)                                        as n
from traffic.observation
group by 1, 2;

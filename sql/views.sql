-- Uppdatera materialiserade vyer (körs efter varje load)
refresh materialized view traffic.top_segments_hourly;

-- (valfritt) enkel vy utan materialisering för “just nu”
create or replace view traffic.current_speed_by_segment as
select
  coalesce(o.road_name, o.measurement_id) as segment,
  avg(o.speed_kmh)                         as avg_speed_kmh_last_15min
from traffic.observation o
where o.ts_utc >= now() - interval '15 minutes'
group by 1;

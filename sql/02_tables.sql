-- Referenstabell: sensorer/mätpunkter
create table if not exists traffic.sensor (
  measurement_id text primary key,
  name           text,
  road_name      text,
  direction      text,
  lon            double precision,
  lat            double precision
);

-- Observationer (råa mätvärden)
create table if not exists traffic.observation (
  obs_id         bigserial primary key,
  measurement_id text references traffic.sensor(measurement_id),
  ts_utc         timestamptz not null,
  speed_kmh      numeric(6,2),
  flow_veh_h     integer,
  occupancy_pct  numeric(5,2),
  lon            double precision,
  lat            double precision,
  road_name      text,
  raw            jsonb not null
);

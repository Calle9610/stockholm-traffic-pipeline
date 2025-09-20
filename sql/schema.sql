-- Schema
create schema if not exists traffic;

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

-- Index för prestanda
create index if not exists obs_ts_idx   on traffic.observation (ts_utc);
create index if not exists obs_meas_idx on traffic.observation (measurement_id);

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

-- (valfritt) privileges – owner har redan fulla rättigheter.

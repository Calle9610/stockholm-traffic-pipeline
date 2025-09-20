-- Index för prestanda
create index if not exists obs_ts_idx   on traffic.observation (ts_utc);
create index if not exists obs_meas_idx on traffic.observation (measurement_id);

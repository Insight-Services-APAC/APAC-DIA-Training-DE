{{ config(materialized='table', contract={'enforced': true}) }}

with src as (
  select * from bronze_sensors_parquet
),
typed as (
  select
    cast(sensor_ts as datetime) as sensor_ts,
    cast(store_id as bigint) as store_id,
    cast(shelf_id as bigint) as shelf_id,
    cast(temperature_c as double) as temperature_c,
    cast(humidity_pct as double) as humidity_pct,
    cast(battery_mv as bigint) as battery_mv
  from src
)
select * from typed;

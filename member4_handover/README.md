# AtmoSync - Member 4 Dashboard Handover

Database: ATMOSYNC_DB
Schema: RAW_DATA_ANALYTICS
Exported: 2026-11-27 07:31 UTC

## CSV files and row counts

- mart_container_summary.csv: 3 rows
- mart_sensor_monitoring.csv: 3 rows
- mart_avocado_commodity_value.csv: 31 rows
- mart_sensor_commodity_value.csv: 31 rows

## Dashboard instructions

1. Use mart_container_summary for container-level cargo KPIs.
2. Use mart_sensor_monitoring for sensor monitoring.
3. Use mart_avocado_commodity_value for avocado analysis.
4. Event-level valuation files overlap. Avoid loading both as
   independent sources without a clear reason.
5. Do not sum event-level cargo values as total container value.
6. Sensor values are recorded measurements, not live readings.
7. Currency: INR.
8. Avocado seed price: Rs. 120 per kg.

These CSV files are point-in-time exports. Refresh after rebuilding
the Snowflake marts when new sensor events arrive.

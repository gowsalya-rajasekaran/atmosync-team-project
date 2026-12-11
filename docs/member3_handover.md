# AtmoSync – Member 3 Handover
## Snowflake Data Engineering and dbt Transformation

**Project:** AtmoSync – IoT Container Monitoring & Market Intelligence
**Module Owner:** Member 3 – Gowsalya
**Validation Date:** 11 December 2026

---

## 1. Role and Responsibilities

Member 3 was responsible for the Snowflake data engineering and dbt transformation components of the AtmoSync project.

Key responsibilities:

- Configure and manage Snowflake database objects.
- Support Kafka-to-Snowflake sensor data ingestion.
- Develop dbt staging models for data cleaning and standardization.
- Develop analytical mart models for reporting.
- Validate data quality and transformation results.
- Perform query performance analysis and document optimization opportunities.
- Maintain dbt testing and scheduled execution workflows.

## 2. Technology Stack

| Component | Technology |
|---|---|
| Data streaming | Apache Kafka |
| Data warehouse | Snowflake |
| Data transformation | dbt Core |
| Database adapter | dbt-snowflake |
| Programming language | Python |
| Analytics layer | Snowflake analytical views and tables |
| BI platform | Apache Superset |

## 3. Snowflake Configuration

| Configuration | Value |
|---|---|
| Database | ATMOSYNC_DB |
| Raw schema | RAW_DATA |
| Analytics schema | RAW_DATA_ANALYTICS |
| Warehouse | COMPUTE_WH |
| Raw sensor table | CONTAINER_EVENTS_RAW |

The raw sensor table stores incoming container sensor events.

The analytics schema contains dbt staging models and analytical marts.

## 4. Data Pipeline Architecture

The implemented data flow:

Python Sensor Simulator
→ Kafka Producer
→ Kafka Topic (`atmosync-sensor-data`)
→ Python Kafka Consumer
→ Snowflake Raw Table
→ Snowflake Sensor View
→ dbt Staging Models
→ dbt Analytical Marts
→ Superset Analytics

### Ingestion and Reliability

The Kafka-to-Snowflake consumer supports:

- Continuous sensor event consumption.
- Event validation.
- Duplicate prevention using Snowflake MERGE.
- Manual Kafka offset commits after successful Snowflake writes.
- Invalid-message handling through a Dead Letter Queue.
- Recovery and retry after a failed Snowflake write.

## 5. dbt Transformation Models

The project contains 12 dbt SQL models.

### Staging Models

- `stg_container_sensors`
- `stg_container_gps`
- `stg_avocado_sensors`

### Analytical Mart Models

- `mart_container_summary`
- `mart_container_latest_location`
- `mart_transport_leg_summary`
- `mart_avocado_commodity_value`
- `mart_container_route_summary`
- `mart_sensor_commodity_value`
- `mart_dashboard_overview`
- `mart_sensor_monitoring`
- `mart_spoilage_arbitrage`

These models prepare standardized and aggregated datasets for downstream analytics and reporting.

## 6. Latest Sensor Ingestion Validation

**Validation date:** 11 December 2026

Kafka sensor ingestion was tested using 10 newly produced sensor events.

Results:

| Validation | Result |
|---|---:|
| Events produced | 10 |
| Events stored in Snowflake | 10 |
| Unique event IDs verified | 10 |
| Events found in dbt staging | 10 |

Raw table:

`ATMOSYNC_DB.RAW_DATA.CONTAINER_EVENTS_RAW`

Staging model:

`ATMOSYNC_DB.RAW_DATA_ANALYTICS.STG_AVOCADO_SENSORS`

All 10 tested event IDs were verified in the staging model.

## 7. Sensor Monitoring Mart Validation

The `mart_sensor_monitoring` model was successfully rebuilt and queried.

Validated results:

| Container | Sensor Events | Avg. Temperature | Avg. Humidity |
|---|---:|---:|---:|
| CONT001 | 22 | 6.17 | 92.39 |
| CONT002 | 27 | 6.00 | 92.22 |
| CONT003 | 22 | 6.08 | 92.08 |

Mart-specific data tests:

- Passed: 11
- Warnings: 0
- Errors: 0

The results represent aggregated sensor data in the mart, not just the 10 newly ingested events.

## 8. Full dbt Build and Test Results

The complete dbt project was rebuilt successfully.

| Validation | Result |
|---|---:|
| Table models | 9 |
| View models | 3 |
| Total models | 12 |
| Total data tests | 116 |
| Tests passed | 116 |
| Warnings | 0 |
| Errors | 0 |

Final validation commands:

```bash
RUN_CACHE_DISABLED=true dbt run
RUN_CACHE_DISABLED=true dbt test
```

Both commands completed successfully on 11 December 2026.

The full test suite was executed again after the final model rebuild, with all 116 tests passing.

## 9. Week 4 Performance Optimization

The performance evaluation focused on:

`ATMOSYNC_DB.RAW_DATA_ANALYTICS.MART_SPOILAGE_ARBITRAGE`

### Benchmark Results

| Metric | Observed Result |
|---|---:|
| Execution status | SUCCESS |
| Query elapsed time | 0.264 seconds |
| Bytes scanned | 6,144 bytes |
| Rows produced | 9 |
| Query Profile execution time | 104 ms |

### Optimization Assessment

- Clustering was not justified for the current data volume.
- A materialized view was not necessary.
- Existing table scan and sort operations were appropriate.
- Performance should be monitored as data volume increases.

The detailed analysis is documented in:

`docs/week4_performance_optimization.md`

## 10. Testing and Documentation

Relevant project documentation:

| File | Purpose |
|---|---|
| `docs/data_dictionary.md` | Data definitions and structure |
| `docs/task8_testing.md` | Kafka ingestion reliability and latest dbt validation |
| `docs/week3_superset_dashboard_guide.md` | Superset dashboard guide |
| `docs/week4_performance_optimization.md` | Query performance evaluation |
| `docs/member3_handover.md` | Member 3 handover |

## 11. Useful Commands for Future Maintenance

Run these commands from the `atmosync_dbt` directory.

### Activate the dbt environment

```bash
source ../dbt_venv/bin/activate
```

### Check dbt version

```bash
dbt --version
```

### List available models

```bash
dbt ls
```

### Build all models

```bash
RUN_CACHE_DISABLED=true dbt run
```

### Run all data tests

```bash
RUN_CACHE_DISABLED=true dbt test
```

### Build a specific model

```bash
RUN_CACHE_DISABLED=true dbt run --select mart_sensor_monitoring
```

### Test a specific model

```bash
RUN_CACHE_DISABLED=true dbt test --select mart_sensor_monitoring
```

## 12. Known Limitations and Pending Validation

The Task 8 testing documentation identifies one remaining reliability scenario:

A hard process crash occurring after a successful Snowflake write but before the Kafka offset commit has not yet been tested as a separate runtime scenario.

Snowflake MERGE provides duplicate protection when an event is replayed, but the exact crash window still requires dedicated validation.

Performance optimization should also be reassessed as the volume of sensor events and analytical workloads increases.

Refer to `docs/task8_testing.md` for the detailed reliability test results and limitations.

## 13. Final Handover Summary

Member 3 completed the Snowflake and dbt implementation and validation activities for the AtmoSync project.

The final validation on 11 December 2026 confirmed:

- 10 newly produced sensor events stored and verified in Snowflake.
- All 10 tested events available in the dbt staging model.
- Successful creation and validation of the sensor monitoring mart.
- 12 dbt models built successfully.
- 116 out of 116 dbt data tests passed.
- Week 4 query performance evaluation documented.
- Existing project documentation updated with the latest validation results.

The Snowflake and dbt components are ready for continued integration and maintenance by the project team.

---
**End of Member 3 Handover**

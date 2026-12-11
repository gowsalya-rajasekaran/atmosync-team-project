# AtmoSync – Week 4 Performance Optimization Report

## 1. Objective

Evaluate the performance of the dbt mart model
`MART_SPOILAGE_ARBITRAGE` in Snowflake and identify suitable
optimization opportunities.

## 2. Query Benchmark

**Target table:** `ATMOSYNC_DB.RAW_DATA_ANALYTICS.MART_SPOILAGE_ARBITRAGE`

**Query ID:** `01c8fe95-000e-42e2-0003-12720015c1e6`

| Metric | Observed Result |
|---|---:|
| Execution status | SUCCESS |
| Total elapsed time (Query History) | 0.264 seconds |
| Bytes scanned | 6,144 bytes |
| Rows produced | 9 |
| Result cache setting | Disabled |

## 3. Query Profile Analysis

The Snowflake Query Profile showed the following operators:

1. TableScan – reads data from MART_SPOILAGE_ARBITRAGE.
2. Sort – sorts the records by potential gross price uplift.
3. Result – produces the final 9 records.

Additional observations:

- Profile execution time: 104 ms.
- Scan progress: 100%.
- Query insights: None detected.
- Percentage scanned from cache: 100%.

The Query History elapsed time and Query Profile execution time
are different measurements and should not be treated as identical.

Although result caching was disabled for the benchmark, the profile
reported 100% scanned from cache. This indicates that disabling
result caching does not necessarily disable warehouse data caching.

## 4. Optimization Assessment

The current mart tables contain a very small volume of data.
The arbitrage query returns only 9 records and scans approximately
6 KB.

Based on the observed workload:

- Clustering is not currently justified.
- A materialized view is not currently necessary.
- The existing table scan and sort operations are appropriate
  for this small dataset.
- Performance should be monitored as data volume increases.

No unnecessary physical optimization changes were introduced.

## 5. Conclusion

The MART_SPOILAGE_ARBITRAGE query executed successfully and
returned all 9 expected records.

The measured baseline was 0.264 seconds with 6,144 bytes scanned.
Snowflake detected no query insights.

The current implementation is suitable for the present data volume.
Future optimization can be reconsidered when the dataset and
query workload grow.

## 6. Evidence

- Snowflake Query History execution metrics.
- Snowflake Query Profile screenshots.
- Query ID: 01c8fe95-000e-42e2-0003-12720015c1e6.

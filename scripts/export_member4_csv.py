
import csv
import os
import zipfile
from pathlib import Path
from datetime import datetime, timezone

import snowflake.connector
from dotenv import load_dotenv

# Load Snowflake credentials
load_dotenv(os.path.expanduser("~/atmosync/.env"))

OUTPUT_DIR = Path("member4_handover")
OUTPUT_DIR.mkdir(exist_ok=True)

TABLES = {
    "mart_container_summary.csv": "MART_CONTAINER_SUMMARY",
    "mart_sensor_monitoring.csv": "MART_SENSOR_MONITORING",
    "mart_avocado_commodity_value.csv": "MART_AVOCADO_COMMODITY_VALUE",
    "mart_sensor_commodity_value.csv": "MART_SENSOR_COMMODITY_VALUE",
}

conn = None

try:
    conn = snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse="COMPUTE_WH",
        database="ATMOSYNC_DB",
        schema="RAW_DATA_ANALYTICS",
        role="ACCOUNTADMIN"
    )

    cursor = conn.cursor()
    row_counts = {}

    for filename, table in TABLES.items():
        query = f"SELECT * FROM {table}"
        cursor.execute(query)

        columns = [column[0] for column in cursor.description]
        rows = cursor.fetchall()

        with (OUTPUT_DIR / filename).open(
            "w", newline="", encoding="utf-8-sig"
        ) as file:
            writer = csv.writer(file)
            writer.writerow(columns)
            writer.writerows(rows)

        row_counts[filename] = len(rows)
        print(f"Exported {filename}: {len(rows)} rows")

    cursor.close()

    readme = f"""# AtmoSync - Member 4 Dashboard Handover

Database: ATMOSYNC_DB
Schema: RAW_DATA_ANALYTICS
Exported: {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}

## CSV files and row counts

"""

    for filename, count in row_counts.items():
        readme += f"- {filename}: {count} rows\n"

    readme += """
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
"""

    (OUTPUT_DIR / "README.md").write_text(readme, encoding="utf-8")

    zip_path = Path("Member4_AtmoSync_Handover.zip")

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as archive:
        for file in OUTPUT_DIR.iterdir():
            if file.is_file():
                archive.write(file, arcname=file.name)

    print("\nExport completed successfully!")
    print(f"ZIP created: {zip_path.resolve()}")

finally:
    if conn is not None:
        conn.close()


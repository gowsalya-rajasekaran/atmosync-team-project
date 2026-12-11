# AtmoSync – Sensor Data Documentation

#

# 1\. Project Overview

#

# The AtmoSync Python Sensor Simulator generates simulated telemetry data for cargo containers carrying mature-green Hass avocados.

#

# The simulator generates temperature, humidity, and vibration readings to help monitor the transportation conditions of avocado shipments.

#

# 2\. Sensor Data Structure

#

# Field| Data Type| Description

# event\_id| String| Unique ID for every sensor event (UUID)

# timestamp| String| Event date and time in UTC

# container\_id| String| Unique cargo container ID

# temperature| Float| Container temperature in Celsius

# humidity| Float| Humidity level in percentage

# vibration| Float| Simulated vibration reading in m/s²

# commodity| String| Type of goods being transported

# quantity\_kg| Integer| Quantity of goods in kilograms

#

# The existing eight-field JSON structure remains unchanged.

#

# 3\. Container Details

#

# Container ID| Commodity| Quantity

# CONT001| Avocados| 500 kg

# CONT002| Avocados| 700 kg

# CONT003| Avocados| 400 kg

#

# All three containers are used for the mature-green Hass avocado shipment simulation.

#

# 4\. Sensor Ranges and Event Generation

#

# The simulator uses the following sensor ranges confirmed by the project team:

#

# Sensor| Normal Range| Abnormal Range

# Temperature| 5–7°C| 2–3.9°C or 8.1–10°C

# Humidity| 90–95%| 80–84.9% or 98.1–100%

# Vibration| 0.1–1.0 m/s²| 1.2–2.0 m/s²

#

# \- Approximately 90% of generated events contain normal readings.

# \- Approximately 10% of generated events contain an abnormal reading in one of the sensor categories.

# \- Both low and high abnormal temperature and humidity readings are simulated.

# \- Occasional abnormal vibration readings are also generated.

# \- A unique UUID is generated for every event.

# \- Timestamps are generated using UTC.

# \- One event is generated every 2 seconds.

# \- The simulator runs continuously until stopped using Ctrl + C.

#

# 5\. JSON Validation

#

# Each generated event is checked for:

#

# \- All eight required fields.

# \- Correct data types.

# \- Valid UUID and UTC timestamp.

# \- Valid container ID, commodity, and quantity.

# \- Temperature and humidity within their allowed ranges.

# \- Normal vibration between 0.1 and 1.0 m/s².

# \- Abnormal vibration between 1.2 and 2.0 m/s².

# \- Valid JSON conversion.

#

# Invalid vibration readings outside the accepted ranges are rejected.

#

# 6\. Kafka and Snowflake Compatibility

#

# \- Each sensor event is represented as one JSON object.

# \- The JSON object can be sent as the value of a Kafka message.

# \- The simulator prints one JSON event per line, making it suitable for streaming data pipelines and further processing for Snowflake.

# \- The simulator generates data only and does not directly modify existing Snowflake records.

#

# 7\. Notes

#

# \- All readings are simulated for project testing.

# \- Normal and abnormal sensor thresholds follow the values confirmed by the project team.

# \- Vibration measurement unit: metres per second squared (m/s²).

# \- Normal vibration range: 0.1–1.0 m/s².

# \- Abnormal vibration range: 1.2–2.0 m/s².

# \- Actual sensor readings and thresholds may differ from the simulated values.
